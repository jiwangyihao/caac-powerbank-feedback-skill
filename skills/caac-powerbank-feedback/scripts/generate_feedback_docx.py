#!/usr/bin/env python3
"""Fill the CAAC feedback form and prepare a plain-text email for review."""

import argparse
from email.message import EmailMessage
from email.policy import SMTP
import hashlib
from http.client import HTTPException
from io import BytesIO
import json
import os
from pathlib import Path
import re
import sys
from urllib.request import urlopen
from xml.dom import minidom
from xml.etree import ElementTree as ET
from zipfile import ZipFile


TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "template.docx"
URL = "https://www.caac.gov.cn/HDJL/YJZJ/202612/P020261211592900745446.docx"
SHA256 = "92d56a0816cb804ba8941df1fdf2ee8d2dd7facce02f1553c2188ab41ad37cda"
DOCUMENT = "word/document.xml"
CONTACT_FIELDS = ("name", "contact", "phone", "email")
COLUMNS = ("clause", "content", "suggestion", "reason")
HEADER = ["序号", "条款", "内容", "修订意见", "修订理由、依据"]
FORM_FILE = "feedback.docx"
MAIL_FILE = "email.txt"
EML_FILE = "draft.eml"
RECIPIENT = "dg@caac.gov.cn"
DOCX_SUBTYPE = "vnd.openxmlformats-officedocument.wordprocessingml.document"


def read_template(args):
    if args.download:
        with urlopen(URL, timeout=20) as response:
            data = response.read(2 * 1024 * 1024)
    else:
        data = args.template.read_bytes()
    if hashlib.sha256(data).hexdigest() != SHA256:
        raise ValueError("模板 SHA-256 与官方空白原件不符；请核对公告和附件版本。")
    return data


def field(value, label, *, multiline=False):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} 必须为非空字符串。")
    if re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ud800-\udfff\ufffe\uffff]", value):
        raise ValueError(f"{label} 含不支持的 XML 字符。")
    if not multiline and (len(value.splitlines()) != 1 or re.search(r"[\r\n\t]", value)):
        raise ValueError(f"{label} 必须为单行。")
    return value.strip().replace("\r\n", "\n").replace("\r", "\n")


def read_input(args):
    data = {key: getattr(args, key) for key in CONTACT_FIELDS}
    if args.json is not None:
        if args.opinion or any(v is not None for v in data.values()):
            raise ValueError("--json 不能与逐项输入混用。")
        if args.json == "-":
            data = json.load(sys.stdin.buffer)
        else:
            data = json.loads(Path(args.json).read_text(encoding="utf-8-sig"))
    else:
        data["opinions"] = [dict(zip(COLUMNS, parts)) for parts in args.opinion or []]

    if not isinstance(data, dict) or set(data) != {*CONTACT_FIELDS, "opinions"}:
        raise ValueError("输入字段应为 name、contact、phone、email、opinions。")
    info = {key: field(data[key], key) for key in CONTACT_FIELDS}
    if not re.fullmatch(r"[^\s@<>;,]+@[^\s@<>;,]+\.[^\s@<>;,]+", info["email"]):
        raise ValueError("email 请填写一个有效的邮箱地址。")
    if not re.search(r"\d", info["phone"]):
        raise ValueError("phone 应包含电话号码。")
    if not isinstance(data["opinions"], list) or not data["opinions"]:
        raise ValueError("请至少提供一条修订意见。")
    rows = []
    for index, item in enumerate(data["opinions"], 1):
        if not isinstance(item, dict) or set(item) != set(COLUMNS):
            raise ValueError(f"第 {index} 条意见应含 clause、content、suggestion、reason。")
        values = [field(item[key], f"第 {index} 条 {key}", multiline=True) for key in COLUMNS]
        rows.append([str(index), *values])
    return info, rows


def write_run(paragraph, text):
    """Inherit the blank cell's character formatting; use Word line breaks and tabs."""
    doc = paragraph.ownerDocument
    run = doc.createElement("w:r")
    run.appendChild(paragraph.getElementsByTagName("w:rPr")[0].cloneNode(True))
    for part in re.split(r"(\n|\t)", text):
        if part in ("\n", "\t"):
            run.appendChild(doc.createElement("w:br" if part == "\n" else "w:tab"))
        elif part:
            node = doc.createElement("w:t")
            node.setAttribute("xml:space", "preserve")
            node.appendChild(doc.createTextNode(part))
            run.appendChild(node)
    paragraph.appendChild(run)


def fill_document(xml, info, rows):
    # The pinned form has two labelled paragraphs followed by a blank contact line.
    # DOM keeps the original namespace declarations, including Word compatibility prefixes.
    with minidom.parseString(xml) as doc:
        unit, contact, email = doc.getElementsByTagName("w:p")[3:6]
        unit.getElementsByTagName("w:t")[1].firstChild.data = info["name"]
        fields = contact.getElementsByTagName("w:t")
        fields[1].firstChild.data = info["contact"] + "　　"
        fields[3].firstChild.data = info["phone"]
        label = unit.getElementsByTagName("w:r")[0].cloneNode(True)
        label.getElementsByTagName("w:t")[0].firstChild.data = "邮箱："
        email.appendChild(label)
        write_run(email, info["email"])

        table = doc.getElementsByTagName("w:tbl")[0]
        blanks = table.getElementsByTagName("w:tr")[1:]
        for blank in blanks:
            table.removeChild(blank)
        for values in rows:
            row = blanks[0].cloneNode(True)
            cells = row.getElementsByTagName("w:tc")
            cells[0].getElementsByTagName("w:t")[0].firstChild.data = values[0]
            for cell, text in zip(cells[1:], values[1:]):
                write_run(cell.getElementsByTagName("w:p")[0], text)
            table.appendChild(row)
        return doc.toxml(encoding="utf-8", standalone=True)


def validate_form(buffer, info, rows):
    w = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

    def text(element):
        parts = []
        for node in element.iter():
            if node.tag == w + "t":
                parts.append(node.text or "")
            elif node.tag == w + "br":
                parts.append("\n")
            elif node.tag == w + "tab":
                parts.append("\t")
        return "".join(parts)

    with ZipFile(buffer) as result:
        if result.testzip() is not None:
            raise ValueError("生成的 DOCX 压缩包损坏。")
        body = ET.fromstring(result.read(DOCUMENT)).find(w + "body")
    contact = [text(p) for p in body.findall(w + "p")[3:6]]
    if contact != [
        f"单位名称：{info['name']}",
        f"联 系 人：{info['contact']}　　联系电话：{info['phone']}",
        f"邮箱：{info['email']}",
    ]:
        raise ValueError("生成的联系区校验失败。")
    table = body.find(w + "tbl")
    actual = [[text(c) for c in tr.findall(w + "tc")] for tr in table.findall(w + "tr")]
    if actual != [HEADER, *rows]:
        raise ValueError("生成的五列表头或意见行校验失败。")


def generate_form(template, info, rows):
    buffer = BytesIO()
    with ZipFile(BytesIO(template)) as source, ZipFile(buffer, "w") as result:
        for entry in source.infolist():
            part = source.read(entry)
            if entry.filename == DOCUMENT:
                part = fill_document(part, info, rows)
            result.writestr(entry, part)
    validate_form(buffer, info, rows)
    return buffer.getvalue()


def draft_email(info, count, form):
    title = "中国民航局关于旅客携带充电宝乘机的规定（征求意见稿）"
    subject = f"关于《{title}》的反馈意见"
    body = (
        "中国民用航空局运输司：\n\n"
        f"您好！现就《{title}》提出 {count} 条意见，详见附件《意见反馈表》。"
        "感谢审阅。\n\n"
        f"{info['name']}\n联系人：{info['contact']}\n"
        f"联系电话：{info['phone']}\n邮箱：{info['email']}\n"
    )
    review = f"收件人：{RECIPIENT}\n主题：{subject}\n附件：{FORM_FILE}\n\n正文：\n{body}"

    # Contact information is not permission to select a sending account.
    draft = EmailMessage(policy=SMTP)
    draft["X-Unsent"] = "1"
    draft["To"] = RECIPIENT
    draft["Subject"] = subject
    draft.set_content(body, charset="utf-8", cte="base64")
    draft.add_attachment(form, maintype="application", subtype=DOCX_SUBTYPE,
                         filename="意见反馈表.docx", disposition="attachment")
    return review.encode("utf-8"), draft.as_bytes()


def save(directory, files):
    directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    created = []
    try:
        for filename, content in files:
            path = directory / filename
            # Exclusive creation also protects existing templates, links and prior drafts.
            fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_BINARY", 0), 0o600)
            created.append(path)
            with os.fdopen(fd, "wb") as stream:
                stream.write(content)
    except OSError:
        for path in created:
            path.unlink(missing_ok=True)
        raise


def main():
    parser = argparse.ArgumentParser(description="生成民航局意见反馈表和邮件草稿，不发送邮件。")
    parser.add_argument("--json", metavar="PATH", help="UTF-8 JSON 文件，或 - 从标准输入读取")
    parser.add_argument("--name", help="单位全称或个人姓名")
    parser.add_argument("--contact", help="联系人")
    parser.add_argument("--phone", help="联系电话")
    parser.add_argument("--email", help="联系邮箱")
    parser.add_argument("--opinion", action="append", nargs=4,
                        metavar=("条款", "内容", "修订意见", "修订理由及依据"), help="可重复")
    templates = parser.add_mutually_exclusive_group()
    templates.add_argument("--template", type=Path, default=TEMPLATE, help="本地原版空表，默认使用内置表")
    templates.add_argument("--download", action="store_true", help="从民航局下载原版空表")
    parser.add_argument("--output-dir", type=Path, default=Path("output"), help="输出目录，默认 output")
    args = parser.parse_args()
    try:
        info, rows = read_input(args)
        form = generate_form(read_template(args), info, rows)
        review, eml = draft_email(info, len(rows), form)
        save(args.output_dir, [(FORM_FILE, form), (MAIL_FILE, review), (EML_FILE, eml)])
    except (ValueError, OSError, HTTPException) as error:
        parser.error(str(error))
    print(f"已生成并校验 {args.output_dir / FORM_FILE}，同目录下有 {MAIL_FILE} 和 {EML_FILE}。")
    print("尚未发送。请本人核对官网期限、收件人、主题、正文与附件。")


if __name__ == "__main__":
    main()
