# 民航局充电宝乘机规定意见反馈 Skill

把你本人的旅行需求和修改建议整理为民航局的 **Word 意见反馈表**和一封**待审邮件**。可以先让助手访谈，也可以不安装技能，直接用 Python 离线填表。非官方工具，不代表民航局，不查询你的设备或邮箱，不自动发信。

## 先核对公告和期限

中国民用航空局运输司于 **2026-12-11** 公开征求《中国民航局关于旅客携带充电宝乘机的规定（征求意见稿）》的意见。单位和个人均可参加。

- **反馈截止日期：2026-12-24**。[公告原文](https://www.caac.gov.cn/HDJL/YJZJ/202612/t20261211_232202.html)：“任何单位和个人如有意见，请填写意见反馈表，于12月24日前发送至 dg@caac.gov.cn。”原文未列截止时分，请提前发送，不要假定 24 日全天有效。先查[意见征集栏目](https://www.caac.gov.cn/HDJL/YJZJ/)有无更新；期限不明先核实，逾期不提交。
- 官方材料：[附件 1 · 征求意见稿 PDF](https://www.caac.gov.cn/HDJL/YJZJ/202612/P020261211592297363556.pdf) · [附件 2 · 意见反馈表 DOCX](https://www.caac.gov.cn/HDJL/YJZJ/202612/P020261211592900745446.docx)。只把本人审定的填好表格作为附件，经个人邮箱发给 **dg@caac.gov.cn**，不要向本仓库提交意见或个人资料。
- **草案不是已生效的乘机新规。** 第六条拟要求境内购买的充电宝符合 GB 47372-2026，写的是“自 2027 年 x 月 x 日起”。[产品标准](https://std.samr.gov.cn/gb/search/gbDetailed?id=4E85DB05F2F71049E06397BE0A0A1E38)的实施日 **2027-04-01** 不是已确定的乘机日期。

## 用助手访谈

下载并解压 [main 源码包](https://github.com/jiwangyihao/caac-powerbank-feedback-skill/archive/refs/heads/main.zip)，在解压后的仓库根目录打开终端。需 Python 3.9+，无需 pip。Windows 可将 `python3` 换成 `py -3`。

**选一个客户端，执行对应的一条命令。** 安装器只复制本技能的固定文件和许可证，不改客户端配置；已存在的同名目录、文件或链接会跳过并返回非零状态。路径是默认用户目录，`~` 表示用户主目录。

| 客户端及路径依据 | 一键安装 | 安装位置 | 新会话中调用 |
| --- | --- | --- | --- |
| [Antigravity](https://antigravity.google/docs/skills/) | `python3 install.py antigravity` | `~/.gemini/config/skills/caac-powerbank-feedback/` | 请使用 caac-powerbank-feedback |
| [Claude Code](https://code.claude.com/docs/en/skills) | `python3 install.py claude` | `~/.claude/skills/caac-powerbank-feedback/` | `/caac-powerbank-feedback` |
| [Codex](https://developers.openai.com/codex/skills/) | `python3 install.py codex` | `~/.agents/skills/caac-powerbank-feedback/` | `$caac-powerbank-feedback` |
| [OMP](https://github.com/can1357/oh-my-pi/blob/main/packages/coding-agent/src/discovery/builtin.ts) | `python3 install.py omp` | `~/.omp/agent/skills/caac-powerbank-feedback/` | `/skill:caac-powerbank-feedback` |
| [Cursor](https://cursor.com/docs/context/skills) | `python3 install.py cursor` | `~/.cursor/skills/caac-powerbank-feedback/` | `/caac-powerbank-feedback` |

也可用 Git 一次下载并安装到全部五个默认目录（只装一个时把 `all` 换成上表对应参数）：

```sh
git clone --depth 1 https://github.com/jiwangyihao/caac-powerbank-feedback-skill.git && python3 caac-powerbank-feedback-skill/install.py all
```

手动导入：将整个 `skills/caac-powerbank-feedback` 目录复制到相应的 `skills/` 下，确保下一层就是 `caac-powerbank-feedback/SKILL.md`。自定义配置目录或 OMP profile 请使用该配置的技能目录。只想本项目可用时，Antigravity、Codex 和 Cursor 可用项目内 `.agents/skills/`，Claude Code 用 `.claude/skills/`，OMP 用 `.omp/skills/`。有些客户端会同时读取通用目录；若已经能发现技能，不必重复安装。更新前自行备份并移走旧的同名目录；卸载只移除本次安装的技能目录。重开会话后试说：

> 请用 caac-powerbank-feedback 先核对官网和期限，再问我乘机时遇到了什么。我想比较新老划断和过渡期，选一种写进表格。不要替我编经历，不要发送邮件。

助手按 [五步流程](skills/caac-powerbank-feedback/SKILL.md)工作。先读[六条摘要](skills/caac-powerbank-feedback/references/draft-summary.md)，再从[论证与替代条文](skills/caac-powerbank-feedback/references/arguments.md)中选择与你有关的部分。可以只建议改进查询或暂存，不必对所有条款表态。

## 不装客户端，直接生成

以下命令从仓库根目录运行。**示例身份、电话和邮箱均为虚构，仅用于试跑，不可直接提交。** `--name` 填单位全称或本人姓名（可注明“个人”）。每个 `--opinion` 后依次是“条款、内容、修订意见、修订理由/依据”，可重复；序号自动填写。

```sh
python3 skills/caac-powerbank-feedback/scripts/generate_feedback_docx.py \
  --name '示例旅客（个人）' --contact '示例旅客' --phone '000-0000-0000' \
  --email 'traveler@example.org' --output-dir output/demo \
  --opinion '第四条备注' '名单由民航局汇总发布并动态更新' \
    '建议提供可按型号和批次查询的统一入口。' '便于出发前核对，减少现场争议。' \
  --opinion '施行日期' '施行日期待定' \
    '建议提前至少60日公布并在购票时提示。' '为跨境旅客和已购票旅客预留准备时间。'
```

生成 `output/demo/feedback.docx` 和 `output/demo/email.txt`（收件人、主题、附件名、正文）。脚本回读校验表头和各行；不会覆盖同名文件，重跑请换输出目录。原表没有邮箱栏，脚本在联系方式下方空白处补充邮箱，保留五列及其版式。请用 Word 或 LibreOffice 打开，检查换页、联系方式、原文和理由。

### 真实资料建议用私密 JSON

命令行参数可能保存在历史记录中。将下列 UTF-8 示例换成你的资料，保存到仓库外的私有文件 `feedback-input.json`，不要上传到对话、公开仓库或 Issue。所有字段都用字符串，`opinions` 至少一条。可用 `\n` 在单元格内换行。

```json
{
  "name": "示例旅客（个人）",
  "contact": "示例旅客",
  "phone": "000-0000-0000",
  "email": "traveler@example.org",
  "opinions": [
    {
      "clause": "第四条备注",
      "content": "名单由民航局汇总发布并动态更新",
      "suggestion": "建议公布统一查询入口并显示更新时间。",
      "reason": "旅客可在到达机场前核验具体批次。"
    }
  ]
}
```

```sh
python3 skills/caac-powerbank-feedback/scripts/generate_feedback_docx.py \
  --json ../feedback-input.json --output-dir ../private-feedback
```

`--json -` 从标准输入读取；JSON 与逐项参数不能混用。模板来源三选一：

- 默认完全离线，使用随附的[空白原表](skills/caac-powerbank-feedback/assets/template.docx)。
- `--template ../blank.docx`：使用另存至本地、未改动的官方原文件。
- `--download`：仅从上述民航局附件 2 地址下载，不上传输入信息。

三种来源均要求 SHA-256 为 `92d56a0816cb804ba8941df1fdf2ee8d2dd7facce02f1553c2188ab41ad37cda`。若不符，先核对新公告和模板版本，不要绕过校验。输出含个人信息；即使有 `.gitignore`，也请置于仓库外，妥善保存或用后删除。

## 审阅与发送

1. 核实每一项事实，不杜撰购买、换新、受阻经历，不代他人发言；没有经历也可明确提出政策建议。
2. 对照公告，逐次审阅实际收件人、主题、完整正文和最终附件。任何改动后重新审阅；生成草稿、沉默或此前授权都不代表同意发送。
3. 建议本人用个人邮箱发送一次。仅当本人看过这次最终版本并明确确认这一次发送，才可由有权限的邮件工具使用该个人邮箱单次发送。不要群发、刷屏、自动重试或定时投递。本项目没有发信功能，也不需要邮箱密码。离线脚本不能判断征集是否仍开放。

离线测试：`python3 -m unittest discover -s tests -p 'test_generate.py' -v`。

本项目原创代码和文档采用 [MPL-2.0](LICENSE)。附件 2 是民航局公开发布的原始空表，保留原有文档属性，来源和权利归原发布方；引用的公告和草案以官网为准。
