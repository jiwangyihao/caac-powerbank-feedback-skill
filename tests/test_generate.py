"""Offline, end-to-end checks using only fictitious contact details."""

from email import policy
from email.parser import BytesParser
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from xml.etree import ElementTree as ET
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "caac-powerbank-feedback"
SCRIPT = SKILL / "scripts" / "generate_feedback_docx.py"
TEMPLATE = SKILL / "assets" / "template.docx"
DIGEST = "92d56a0816cb804ba8941df1fdf2ee8d2dd7facce02f1553c2188ab41ad37cda"
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
HEADER = ["序号", "条款", "内容", "修订意见", "修订理由、依据"]


def paragraph_text(element):
    separators = {W + "br": "\n", W + "tab": "\t"}
    return "".join(separators.get(n.tag, n.text or "") for n in element.iter())


def document(path):
    with ZipFile(path) as archive:
        return ET.fromstring(archive.read("word/document.xml"))


def table_rows(doc):
    table, = doc.iter(W + "tbl")
    return [[paragraph_text(cell) for cell in row.findall(W + "tc")]
            for row in table.findall(W + "tr")]


class FeedbackTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.work = Path(temp.name)
        self.out = self.work / "草稿"
        self.form = self.out / "feedback.docx"
        self.mail = self.out / "email.txt"
        self.eml = self.out / "draft.eml"
        self.data = {
            "name": "示例单位 <甲 & 乙>",
            "contact": "示例旅客",
            "phone": "000-0000-0000",
            "email": "traveler+demo@example.org",
            "opinions": [{
                "clause": "第四条备注",
                "content": "型号、批次和品牌动态更新",
                "suggestion": "公布官网查询入口。",
                "reason": "便于提前核验。",
            }],
        }

    def invoke(self, *options, stdin="", success=True, script=SCRIPT):
        result = subprocess.run(
            [sys.executable, str(script), "--output-dir", str(self.out), *map(str, options)],
            cwd=self.work, input=stdin, capture_output=True, encoding="utf-8",
            env={**os.environ, "PYTHONUTF8": "1"},
        )
        if success:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn("Traceback", result.stderr)
        return result

    def from_stdin(self, *options, **kwargs):
        return self.invoke("--json", "-", *options, stdin=json.dumps(self.data), **kwargs)

    def test_single_row_contacts_mail_and_original_layout(self):
        self.from_stdin()
        doc = document(self.form)
        self.assertEqual(table_rows(doc), [HEADER, ["1", *self.data["opinions"][0].values()]])
        area = "\n".join(paragraph_text(p) for p in doc.find(W + "body").findall(W + "p"))
        draft = self.mail.read_text(encoding="utf-8")
        for key in ("name", "contact", "phone", "email"):
            self.assertIn(self.data[key], area)
            self.assertIn(self.data[key], draft)
        self.assertIn("意见反馈表", area)
        self.assertIn("邮箱：", area)
        self.assertTrue(draft.startswith("收件人：dg@caac.gov.cn\n主题：关于《中国民航局关于旅客携带充电宝乘机的规定（征求意见稿）》"))
        self.assertIn("附件：feedback.docx", draft)
        self.assertIn("正文：\n中国民用航空局运输司：", draft)
        self.assertIn("1 条意见", draft)
        original = document(TEMPLATE)
        for tag in ("sectPr", "tblPr", "tblGrid", "tcPr", "pPr"):
            self.assertEqual(ET.tostring(next(doc.iter(W + tag))),
                             ET.tostring(next(original.iter(W + tag))))
        with ZipFile(TEMPLATE) as before, ZipFile(self.form) as after:
            self.assertEqual(before.namelist(), after.namelist())
            for name in before.namelist():
                if name != "word/document.xml":
                    self.assertEqual(before.read(name), after.read(name), name)
        self.assertEqual(hashlib.sha256(TEMPLATE.read_bytes()).hexdigest(), DIGEST)

    def assert_eml_matches_form(self):
        raw = self.eml.read_bytes()
        self.assertNotIn(b"\n", raw.replace(b"\r\n", b""))
        message = BytesParser(policy=policy.strict).parsebytes(raw)
        self.assertEqual(message["X-Unsent"], "1")
        self.assertEqual(message.get_all("To"), ["dg@caac.gov.cn"])
        for header in ("From", "Cc", "Bcc"):
            self.assertNotIn(header, message)
        self.assertEqual(message["Subject"], "关于《中国民航局关于旅客携带充电宝乘机的规定（征求意见稿）》的反馈意见")
        self.assertEqual(message.get_content_type(), "multipart/mixed")
        body = message.get_body(preferencelist=("plain",))
        self.assertEqual(body.get_content_charset(), "utf-8")
        review = self.mail.read_text(encoding="utf-8")
        self.assertIn(f"主题：{message['Subject']}\n", review)
        self.assertEqual(body.get_content().replace("\r\n", "\n"), review.split("正文：\n", 1)[1])
        attachment, = message.iter_attachments()
        self.assertEqual(attachment.get_filename(), "意见反馈表.docx")
        self.assertEqual(attachment.get_content_disposition(), "attachment")
        self.assertEqual(attachment.get_content_type(),
                         "application/vnd.openxmlformats-officedocument.wordprocessingml.document")
        self.assertEqual(attachment.get_payload(decode=True), self.form.read_bytes())

    def test_eml_uses_actual_completed_form_and_utf8_body(self):
        self.from_stdin()
        self.assert_eml_matches_form()
        self.assertNotEqual(self.form.read_bytes(), TEMPLATE.read_bytes())

    def test_json_file_expands_past_blank_rows_and_preserves_characters(self):
        self.data["opinions"] = [
            {"clause": f"条款 {i}", "content": "100 < Wh ≤ 160 & “批准”",
             "suggestion": f"建议 {i}：<保留>\r\n  第二行\t再说明", "reason": "中文、引号 ' 和 > 符号"}
            for i in range(1, 8)
        ]
        source = self.work / "输入.json"
        source.write_text(json.dumps(self.data, ensure_ascii=False), encoding="utf-8")
        self.invoke("--json", source)
        expected = [HEADER]
        for i, item in enumerate(self.data["opinions"], 1):
            expected.append([str(i), *[v.replace("\r\n", "\n") for v in item.values()]])
        self.assertEqual(table_rows(document(self.form)), expected)
        self.assertIn("7 条意见", self.mail.read_text(encoding="utf-8"))
        self.assert_eml_matches_form()

    def test_cli_repeated_opinions_and_local_template(self):
        blank = self.work / "空白 表格.docx"
        blank.write_bytes(TEMPLATE.read_bytes())
        first = ["第二条", "能量", "标明 Wh", "便于识别"]
        second = ["施行日期", "待定", "提前公告", "预留准备期"]
        self.invoke("--name", "示例旅客（个人）", "--contact", "示例旅客",
                    "--phone", "00000000", "--email", "test@example.com",
                    "--opinion", *first, "--opinion", *second, "--template", blank)
        self.assertEqual(table_rows(document(self.form)), [HEADER, ["1", *first], ["2", *second]])
        self.assertIn("示例旅客（个人）", self.mail.read_text(encoding="utf-8"))
        self.assertEqual(hashlib.sha256(blank.read_bytes()).hexdigest(), DIGEST)
        self.assert_eml_matches_form()

    def test_invalid_inputs_never_leave_partial_outputs(self):
        opinion = self.data["opinions"][0]
        for patch in [
            {"opinions": []}, {"opinions": "一条"}, {"opinions": [{"reason": "不完整"}]},
            {"opinions": [dict(opinion, reason="  ")]},
            {"opinions": [dict(opinion, content="非法\x00字符")]},
            {"name": ""}, {"contact": "示例\n换行"}, {"phone": 0},
            {"email": "无地址"}, {"email": "one@example.com\nCc: two@example.org"},
        ]:
            with self.subTest(patch=patch):
                self.invoke("--json", "-", stdin=json.dumps({**self.data, **patch}), success=False)
        self.invoke("--json", "-", stdin="{", success=False)
        self.invoke("--name", "示例", success=False)
        self.from_stdin("--name", "混合来源", success=False)
        self.from_stdin("--template", TEMPLATE, "--download", success=False)
        self.assertFalse(self.form.exists())
        self.assertFalse(self.mail.exists())
        self.assertFalse(self.eml.exists())

    def test_modified_or_missing_template_is_rejected(self):
        other = self.work / "other.docx"
        self.from_stdin("--template", other, success=False)
        other.write_bytes(TEMPLATE.read_bytes() + b"changed")
        result = self.from_stdin("--template", other, success=False)
        self.assertIn("SHA-256", result.stderr)
        self.assertFalse(self.form.exists())
        self.assertFalse(self.mail.exists())
        self.assertFalse(self.eml.exists())

    def test_no_overwrite_of_template_or_existing_draft(self):
        self.out.mkdir()
        self.form.write_bytes(TEMPLATE.read_bytes())
        self.from_stdin("--template", self.form, success=False)
        self.assertEqual(hashlib.sha256(self.form.read_bytes()).hexdigest(), DIGEST)
        self.assertFalse(self.mail.exists())
        self.form.unlink()
        self.mail.write_text("先前的草稿", encoding="utf-8")
        self.from_stdin(success=False)
        self.assertEqual(self.mail.read_text(encoding="utf-8"), "先前的草稿")
        self.assertFalse(self.form.exists())
        self.assertFalse(self.eml.exists())

    def test_eml_collision_rolls_back_both_new_files(self):
        self.out.mkdir()
        self.eml.write_bytes(b"existing private draft")
        self.from_stdin(success=False)
        self.assertEqual(self.eml.read_bytes(), b"existing private draft")
        self.assertFalse(self.form.exists())
        self.assertFalse(self.mail.exists())

    def test_install_all_in_isolated_home_and_preserve_personal_skill(self):
        home = self.work / "home"
        env = {**os.environ, "HOME": str(home), "USERPROFILE": str(home), "PYTHONUTF8": "1"}
        destinations = [".gemini/config/skills", ".claude/skills", ".agents/skills",
                        ".omp/agent/skills", ".cursor/skills"]
        cmd = [sys.executable, str(ROOT / "install.py")]
        result = subprocess.run([*cmd, "all"], cwd=self.work, env=env, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        for folder in destinations:
            dest = home / folder / SKILL.name
            for relative in ("SKILL.md", "references/draft-summary.md", "references/arguments.md",
                             "references/delivery.md",
                             "assets/template.docx", "scripts/generate_feedback_docx.py"):
                self.assertEqual((dest / relative).read_bytes(), (SKILL / relative).read_bytes())
        installed = home / ".omp/agent/skills" / SKILL.name
        self.from_stdin(script=installed / "scripts" / SCRIPT.name)
        self.assertEqual(table_rows(document(self.form))[1][1], "第四条备注")
        personal = installed / "SKILL.md"
        personal.write_text("本地修改", encoding="utf-8")
        result = subprocess.run([*cmd, "omp"], cwd=self.work, env=env, capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(personal.read_text(encoding="utf-8"), "本地修改")


if __name__ == "__main__":
    unittest.main()
