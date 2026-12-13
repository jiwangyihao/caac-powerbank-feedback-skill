这个助手帮你把充电宝乘机意见填进官方 Word 表格、写好邮件草稿，方便你在 **2026 年 12 月 24 日前** 向民航局反馈。

## 最快用法：复制这一句话发给你的 AI 助手

**整块复制，发给助手就行，不用自己敲命令。**

```text
请用 https://github.com/jiwangyihao/caac-powerbank-feedback-skill
帮我向民航局反馈充电宝乘机意见。
先问我的真实情况，填好表和邮件，等我确认再发。

已安装就直接用，无需重装。未安装且有终端，请自动执行：
npx skills add jiwangyihao/caac-powerbank-feedback-skill
如果你是 OMP，可在本地安装并直接读取技能流程。
没有终端，请直接读取下面的流程和所需参考资料：
https://raw.githubusercontent.com/jiwangyihao/caac-powerbank-feedback-skill/main/skills/caac-powerbank-feedback/SKILL.md
若打不开，改用这个直连备选：
https://fastly.jsdelivr.net/gh/jiwangyihao/caac-powerbank-feedback-skill@main/skills/caac-powerbank-feedback/SKILL.md
相对路径请从所选来源的同一技能目录读取，空表不可用时取民航局附件 2。

先核对民航局最新公告和“12月24日前”的截止要求，逾期不提交。
问我怎么出行、用什么充电宝、想改哪条，让我选理由和方案。
只写真实情况，填好官方反馈表 feedback.docx，
生成附有这份表格的邮件草稿 draft.eml。
如果不能联网或生成文件，请直说，给我可复制的内容和手动步骤。

请展示发件账号、收件人、主题、完整正文和附件给我审阅。
只有我明确确认本次发送，且你已有获授权的个人邮箱发信工具，
才可带附件向 dg@caac.gov.cn 发送一次，结果不明不要重发。
网页邮箱只在我授权后预填并核对附件，停在发送前，由我点击。
```

## 方式二：手动一行命令安装

在新项目的终端安装（需要 Node.js、npx、Git 和网络）：

```sh
npx skills add jiwangyihao/caac-powerbank-feedback-skill
```

按提示选择客户端和安装范围，重开会话后发上面的提示词即可。已安装无需重装。

**没有邮箱权限也能用。** 打开 `draft.eml`，里面已经附好填完的 Word。若只能预览，就用自己的邮箱新建邮件，复制收件人、主题和正文，手动附上 `feedback.docx`。也可以明确授权助手在你已登录的个人网页邮箱里预填并核对附件，**停在发送前，由你点击**。安装技能不会授予邮箱权限。

<details>
<summary>指定客户端安装、网络不通时的备选链接和完整技能下载</summary>

下列命令任选一条。用 `skills` 1.10.1 在空项目逐项验证过安装文件，没操作真实邮箱。`-y` 跳过确认，请只在**没有同名技能的新项目**使用；已有安装先备份，或用文末不覆盖同名目录的安装器。

| 客户端 | 在项目根目录执行 |
| --- | --- |
| Claude Code | `npx --yes skills add jiwangyihao/caac-powerbank-feedback-skill -a claude-code -y` |
| Codex CLI | `npx --yes skills add jiwangyihao/caac-powerbank-feedback-skill -a codex -y` |
| Antigravity | `npx --yes skills add jiwangyihao/caac-powerbank-feedback-skill -a antigravity -y` |
| Cursor | `npx --yes skills add jiwangyihao/caac-powerbank-feedback-skill -a cursor -y` |
| Windsurf | `npx --yes skills add jiwangyihao/caac-powerbank-feedback-skill -a windsurf -y` |
| OpenClaw | `npx --yes skills add jiwangyihao/caac-powerbank-feedback-skill -a openclaw -y` |
| Gemini CLI | `npx --yes skills add jiwangyihao/caac-powerbank-feedback-skill -a gemini-cli -y` |
| OMP 默认配置 | `git clone --depth 1 https://github.com/jiwangyihao/caac-powerbank-feedback-skill.git && python3 caac-powerbank-feedback-skill/install.py omp` |

OpenClaw 要在实际运行助手的工作区安装，不是在 ClawBot 聊天框里执行。OMP 用原生安装器，不假设有 `-a omp`。[安装器支持列表](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)会随版本变化。

纯网页聊天没有终端时，跳过安装，把[五步流程](skills/caac-powerbank-feedback/SKILL.md)和你选的[论据](skills/caac-powerbank-feedback/references/arguments.md)交给助手。不能生成文件时，由你下载[官方空表](https://www.caac.gov.cn/HDJL/YJZJ/202612/P020261211592900745446.docx)填入建议，或用文末的本地命令。不要将个人证件或邮箱密码交给助手。

### 安装或读取遇到网络问题

若卡在下载 npm 安装工具这一步，macOS / Linux 可只对本次命令使用国内 npm 源：

```sh
NPM_CONFIG_REGISTRY=https://registry.npmmirror.com npx skills add jiwangyihao/caac-powerbank-feedback-skill
```

这只改变本次 npm 包的下载来源，不修改系统或用户的默认源，也不改变从 GitHub 拉取仓库的地址。若失败的是 Git 拉取，请改用下面的完整源码包，不要反复换 npm 源。

**完整导入，不要只保存 `SKILL.md`。** 下载 [GitHub 源码 ZIP](https://github.com/jiwangyihao/caac-powerbank-feedback-skill/archive/refs/heads/main.zip) 并解压，把其中整个 `skills/caac-powerbank-feedback/` 目录复制到客户端的技能目录中，保留 `references/`、`scripts/`、`assets/` 三个子目录。已有同名目录不要覆盖。也可在解压后的仓库根目录使用 `install.py`。如果已有自己核验过的可信 Git 镜像，先与[上游提交记录](https://github.com/jiwangyihao/caac-powerbank-feedback-skill/commits/main/)比对提交号再导入。公开仓库不需要提供令牌、密码或个人资料，不要把凭据交给中转站。

逐个下载时，按表中位置保存全部六个文件。相对路径从所选来源的 `SKILL.md` 所在目录解析，不要在不同版本之间拼接脚本和说明。`@main` 跟随分支，但 CDN 可能缓存旧内容；HTTP 200 也不代表最新。网络可用性因地区而异，版本存疑时以同一提交的完整源码包为准。

| 技能目录中的位置 | GitHub 原文件 | Fastly / jsDelivr 备选 |
| --- | --- | --- |
| `SKILL.md` | [五步流程](https://raw.githubusercontent.com/jiwangyihao/caac-powerbank-feedback-skill/main/skills/caac-powerbank-feedback/SKILL.md) | [五步流程](https://fastly.jsdelivr.net/gh/jiwangyihao/caac-powerbank-feedback-skill@main/skills/caac-powerbank-feedback/SKILL.md) |
| `references/arguments.md` | [可选论据](https://raw.githubusercontent.com/jiwangyihao/caac-powerbank-feedback-skill/main/skills/caac-powerbank-feedback/references/arguments.md) | [可选论据](https://fastly.jsdelivr.net/gh/jiwangyihao/caac-powerbank-feedback-skill@main/skills/caac-powerbank-feedback/references/arguments.md) |
| `references/delivery.md` | [四级交付](https://raw.githubusercontent.com/jiwangyihao/caac-powerbank-feedback-skill/main/skills/caac-powerbank-feedback/references/delivery.md) | [四级交付](https://fastly.jsdelivr.net/gh/jiwangyihao/caac-powerbank-feedback-skill@main/skills/caac-powerbank-feedback/references/delivery.md) |
| `references/draft-summary.md` | [草案摘要](https://raw.githubusercontent.com/jiwangyihao/caac-powerbank-feedback-skill/main/skills/caac-powerbank-feedback/references/draft-summary.md) | [草案摘要](https://fastly.jsdelivr.net/gh/jiwangyihao/caac-powerbank-feedback-skill@main/skills/caac-powerbank-feedback/references/draft-summary.md) |
| `scripts/generate_feedback_docx.py` | [本地填表脚本](https://raw.githubusercontent.com/jiwangyihao/caac-powerbank-feedback-skill/main/skills/caac-powerbank-feedback/scripts/generate_feedback_docx.py) | [本地填表脚本](https://fastly.jsdelivr.net/gh/jiwangyihao/caac-powerbank-feedback-skill@main/skills/caac-powerbank-feedback/scripts/generate_feedback_docx.py) |
| `assets/template.docx` | [官方空白表](https://raw.githubusercontent.com/jiwangyihao/caac-powerbank-feedback-skill/main/skills/caac-powerbank-feedback/assets/template.docx) | [尝试下载，可能返回 403](https://fastly.jsdelivr.net/gh/jiwangyihao/caac-powerbank-feedback-skill@main/skills/caac-powerbank-feedback/assets/template.docx) |

**空表例外：** Fastly 的 DOCX 链接可能返回 403。请改用[民航局附件 2](https://www.caac.gov.cn/HDJL/YJZJ/202612/P020261211592900745446.docx)、上表的 GitHub 原件或 ZIP 内的空表，保存到 `assets/template.docx`；也可让脚本用 `--download` 从民航局下载。不能把错误页另存为 Word。原件 SHA-256：`92d56a0816cb804ba8941df1fdf2ee8d2dd7facce02f1553c2188ab41ad37cda`；脚本会校验，不匹配就停止。

</details>

## 想提哪条，自己选

- [ ] 第二条：长途、多设备或几块小容量充电宝，怎样兼顾数量和总能量？
- [ ] 第四条及备注：怎么查认证、召回和具体批次？现场能否暂存或合规寄回？
- [ ] 第六条：刚买的合规 3C 产品怎么办？可选新老划断，或给足自然过渡期。
- [ ] 其他条款或整体程序：购买地如何核实，机上禁用怎么告知，何时施行，有什么依据？

对照[六条摘要](skills/caac-powerbank-feedback/references/draft-summary.md)和[按条款选理由与替代文字](skills/caac-powerbank-feedback/references/arguments.md)。没有亲历也能提建议，不必编故事，更不用把所有论点都放进一封信。第六条针对境内购买的充电宝，草案仍写“2027 年 x 月 x 日”；[产品标准实施日 2027-04-01](https://std.samr.gov.cn/gb/search/gbDetailed?id=4E85DB05F2F71049E06397BE0A0A1E38)不是已确定的乘机日期。

## 核对后再发

[民航局 2026-12-11 公告](https://www.caac.gov.cn/HDJL/YJZJ/202612/t20261211_232202.html)原文：“任何单位和个人如有意见，请填写意见反馈表，于12月24日前发送至 dg@caac.gov.cn。”**反馈截止日期：2026-12-24**。没写具体时分，建议提前。[查看最新公告](https://www.caac.gov.cn/HDJL/YJZJ/) · [征求意见稿 PDF](https://www.caac.gov.cn/HDJL/YJZJ/202612/P020261211592297363556.pdf) · [空白 Word](https://www.caac.gov.cn/HDJL/YJZJ/202612/P020261211592900745446.docx)。逾期不提交。

**手机上约 30 秒：** 保存填好的 Word → 打开个人邮箱写信 → 从 `email.txt` 分别复制收件人、主题和“正文：”之后的内容 → 点回形针只附填好的 Word → 打开附件，核对本人信息、每条意见和收件人 `dg@caac.gov.cn` → 本人确认后发送一次。不要附空表、JSON、TXT 或 EML。

默认由你发送。只有已授权的个人邮箱工具支持附件和结果核查，且你逐次看过最终发件账号、收件人、主题、全文、附件并明确确认本次发送，才可代发一次。任何改动都要重新确认；结果不明先查已发送，不重发、不群发。[四级交付指南：客户端能力、打开草稿、网页版和回执](skills/caac-powerbank-feedback/references/delivery.md)。

<details>
<summary>进阶 / 开发者说明：原生安装、离线填表、JSON、模板校验和测试</summary>

### 不用 npx 的五端安装器

下载并解压 [ZIP](https://github.com/jiwangyihao/caac-powerbank-feedback-skill/archive/refs/heads/main.zip)，从仓库根目录执行。需要 Python 3.9+，不用 pip；Windows 可以用 `py -3` 替换 `python3`。安装器只复制技能发布文件和许可证，不改配置。遇到同名文件、目录或链接会跳过并返回非零状态。

| 客户端 | 命令 | 默认用户技能目录 |
| --- | --- | --- |
| [Antigravity](https://antigravity.google/docs/skills/) | `python3 install.py antigravity` | `~/.gemini/config/skills/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `python3 install.py claude` | `~/.claude/skills/` |
| [Codex CLI](https://developers.openai.com/codex/skills/) | `python3 install.py codex` | `~/.agents/skills/` |
| [OMP](https://github.com/can1357/oh-my-pi/blob/main/packages/coding-agent/src/discovery/builtin.ts) | `python3 install.py omp` | `~/.omp/agent/skills/` |
| [Cursor](https://cursor.com/docs/context/skills) | `python3 install.py cursor` | `~/.cursor/skills/` |

`python3 install.py all` 安装到上表五处。也可将整个 `skills/caac-powerbank-feedback` 复制到相应目录，确保下一层是 `caac-powerbank-feedback/SKILL.md`。自定义配置或 OMP profile 请用其实际目录。已能发现技能的客户端不用重复安装；更新前备份并移走旧的同名目录，卸载只移除本次安装的目录。

### 直接试跑

以下均为虚构资料，不可直接提交。`--name` 填单位全称或本人姓名。`--opinion` 后依次是条款、内容、修订意见、修订理由和依据，可重复。

```sh
python3 skills/caac-powerbank-feedback/scripts/generate_feedback_docx.py \
  --name '示例旅客（个人）' --contact '示例旅客' --phone '000-0000-0000' \
  --email 'traveler@example.org' --output-dir output/demo \
  --opinion '第四条备注' '名单由民航局汇总发布并动态更新' \
    '建议提供可按型号和批次查询的统一入口。' '便于出发前核对，减少现场争议。' \
  --opinion '施行日期' '施行日期待定' \
    '建议提前至少60日公布并在购票时提示。' '为跨境旅客和已购票旅客预留准备时间。'
```

`output/demo/` 中会有 `feedback.docx`、`email.txt` 和 `draft.eml`。脚本回读校验五列表头和意见行，原表没有邮箱栏，邮箱补在联系区。EML 内的 `意见反馈表.docx` 与这次生成的 Word 字节相同。它是生成时的快照，手动改过 Word 就要换掉旧附件并重新审阅。原文件不覆盖，重跑换目录。脚本不登录邮箱、不发信，也不能判断是否逾期。

### 私密 JSON 输入

真实资料不要放进命令历史、共享对话、仓库或 Issue。在仓库外的私有文件 `feedback-input.json` 填入以下结构，使用 UTF-8。所有字段均为字符串，`opinions` 至少一条，单元格可以用 `\n` 换行。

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

`--json -` 从标准输入读取。JSON 和逐项参数不能混用。输出包含个人资料，即使有 `.gitignore` 也请放在仓库外，用后妥善清理。

### 模板和验证

默认离线使用[内置原表](skills/caac-powerbank-feedback/assets/template.docx)。可选 `--template ../blank.docx` 读取未改动的本地原件，或 `--download` 只下载民航局附件 2，不上传个人资料。三种来源均校验 SHA-256：`92d56a0816cb804ba8941df1fdf2ee8d2dd7facce02f1553c2188ab41ad37cda`。不符时请先核对新公告和模板，不绕过校验。

全量离线测试：`python3 -m unittest discover -s tests -v`。

</details>

非官方工具。原创代码和文档采用 [MPL-2.0](LICENSE)；官方空表保留原有文档属性，来源和权利归原发布方。
