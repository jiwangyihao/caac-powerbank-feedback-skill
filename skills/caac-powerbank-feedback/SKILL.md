---
name: caac-powerbank-feedback
description: 就民航局 2026 年旅客携带充电宝乘机规定征求意见稿核实期限、访谈真实需求、按条款选建议，生成官方 Word 反馈表和带附件的 EML 草稿；根据本人权限选择交付方式，不自动发送。不用于判断某个充电宝能否登机。
---

# 旅客携带充电宝乘机规定：公众意见反馈

**一行安装：** `npx skills add jiwangyihao/caac-powerbank-feedback-skill`。仅供尚未安装且有 Node.js、Git、网络的本地客户端，在新项目中按提示操作。OMP 可从仓库根目录用 `python3 install.py omp`；ClawBot 要在 OpenClaw 工作区安装；纯网页对话不执行安装，走 L4。已加载本技能就不要重装。安装不代表获得发信授权。

以下路径均相对于本 `SKILL.md` 所在目录。按顺序完成；征集已结束时不进入提交流程。不要批量生成不同身份或轮换措辞的信件。

没有本地安装或链接打不开时，见文末[完整技能下载与导入](#完整技能下载与导入)。在线读取时按当前来源解析相对路径，能读到本页不代表已取得脚本和空表。

## 1. 先查官网、附件与今天的日期

打开[民航局意见征集栏目](https://www.caac.gov.cn/HDJL/YJZJ/)及[公告原文](https://www.caac.gov.cn/HDJL/YJZJ/202612/t20261211_232202.html)，查有无更正、延期或新版本。核对署名、发布日期、收件人、两件附件及当前日期（北京时间），向用户报告来源和结论。用[六条摘要与原文链接](references/draft-summary.md)定位，逐条以最新 PDF 为准。

- 2026-12-11 公告面向任何单位和个人，反馈截止日期 **2026-12-24**；原文“于12月24日前发送至 dg@caac.gov.cn”。未说明具体时分，建议提前，不承诺 24 日当天仍受理。逾期不提交；当天受理范围不明、无法联网核验或来源冲突时，只能作离线讨论或留存草稿，说明限制，不发送。
- 不把征求意见稿当成生效规则。第六条的乘机日期仍为“2027 年 x 月 x 日”；不能拿产品标准实施日代填。模板或收件人已更新时停用本版生成结果，先核实新要求。

## 2. 访谈本人，确认立场

只问还不知道且与意见有关的问题，先听回答再写。可分轮询问：

- 哪类出行最受影响：境内、境内始发的国际（地区）航班、中转或临时出差？具体痛点是续航需求、换新成本、型号难查、购买凭证、现场处置，还是其他？区分真实遭遇与预期困难。
- 有没有在境内购买、带清晰 CCC（3C）标识且仍完好的充电宝？何时购入，是否因 2025 年要求换过？是否核过额定能量、召回及证书状态？没有或不知道就如实记，不假定合规，也不索要证件、订单、行程单或设备序列号。
- 本人同意哪些安全措施，反对或想修改哪一处？涉及第六条时，愿意主张保留合规存量，还是愿意接受有期限的过渡？也可只提其他条款。不要替用户指定立场。

## 3. 有据选择论点，先让本人核对内容

打开[按条款选择论证和替代条文](references/arguments.md)。请本人自由勾选、补充或跳过，可以多选，也可以只写自己的一个问题。一次只围绕所选项追问细节，不把整份论证库拼成范文。

- [ ] 第一至五条的具体防线，或第二条件数、总能量与长程多设备需求。放宽前要核对 ICAO 限制；集中能量的风险是待评估假设。
- [ ] 第四条及备注：分别查 CCC 状态和召回，讨论名单权限、预告、查询和现场兜底。
- [ ] 第四、六条的购买地举证，或第六条存量换新、风险比较、信赖与资源成本。若修改第六条末句，请本人在 A 新老划断、B 大幅过渡中二选一，不同时要求永久保留和统一退出。
- [ ] 其他条款、上位法依据、程序、施行时间和宣贯。没有证据不要称已经违法，也不要把专家解读当作永久承诺。

可从比例原则、信赖保护与不溯及既往的边界、二次淘汰和资源浪费、按具体风险靶向治理、购买地与安检可操作性切入。动态名单查询、暂存寄回兜底和宣贯缓冲期均要标成**建议**，不要编成已提供的服务。分清草案原文、可核实的背景、本人经历、推断与主张；不用虚假统计、绝对法律结论或未经核实的安全断言。

每项先列“条款｜内容（原文或标明是摘要）｜修订意见（可执行的替代文字）｜修订理由、依据（事实、影响、为什么这样改）”。一行一事，措辞具体克制，保留航空安全目标。让本人纠正事实并选定版本；没有亲历也可只提制度建议。不刷屏、不群发、不冒名。

## 4. 本地生成表格和邮件草稿

征得同意后再处理必要联系资料。个人用本人姓名并可注明“个人”，单位用获授权的单位名称。**优先让本人在本机填写私有 JSON**，无需将电话或邮箱贴入对话。不要把个人文件放进代码仓库、技能目录、共享日志或命令历史。缺字段时先请本人本地补齐，不能拿示例值代填。

在技能目录运行以下命令，`INPUT` 是仓库外的 UTF-8 文件路径、`OUT` 是本次私有输出目录，两者由本人指定：

```sh
python3 scripts/generate_feedback_docx.py --json "$INPUT" --output-dir "$OUT"
```

JSON 对象需含 `name`（单位或个人名称）、`contact`、`phone`、`email` 四个字符串和非空 `opinions` 数组。每项为四个字符串字段：`clause`、`content`、`suggestion`、`reason`，分别对应上一步四项。`--json -` 可读标准输入。逐项参数参见 `--help`。默认离线使用 [assets/template.docx](assets/template.docx)；也可加 `--template 路径` 读取本地原件或 `--download` 从民航局下载原件。不符原件校验时停止，不用其他表格冒充。

核对三个实际输出：`feedback.docx` 是填好的原表五列，序号连续，邮箱补在联系区；`email.txt` 给本人核对和复制；`draft.eml` 内嵌本次 Word，附件显示为 `意见反馈表.docx`。三者都含个人资料。让本人打开文档检查换页和每项意见。若后来编辑 Word，旧 EML 不会更新，须重新生成或移除旧附件再附定稿；不能重复附。用户本地完成的步骤或你没有生成、打开的文件，不得声称已经核验。无文件能力时走 L4。

## 5. 按实际权限交付，展示定稿，逐次明确确认

先读[四级交付与工具核验指南](references/delivery.md)。只依据本次可用工具、本人授权和偏好选择**一种**路径，默认停在草稿；不读无关邮件或工作资料，不探测账号、不试发。私下完整展示本人发件账号、唯一收件人 `dg@caac.gov.cn`、实际主题、完整正文和唯一 Word 附件的名称与内容（联系区和所有意见）。再核公告、期限和附件版本。无法私下完整展示，一律交本人自行审阅和操作。

- **L1 个人邮箱工具**：只有本人要求代发，且已有 Gmail / Outlook / Apple Mail MCP、himalaya、gws、gog 或 SMTP 等明确的个人账号能力，支持附实际文件和核实结果，才考虑此级。取得下述本次确认后仅调用一次。核对已发送记录或服务端回执；只报告能证实的状态，受理不等于送达。超时或状态不明，停止，查证，不重试、不换通道补发。
- **L2 本地草稿**：交付上述三个文件。由本人用邮件客户端打开、确认发件账号和唯一附件后操作。只读或丢附件就新建邮件并重新附 Word。
- **L3 网页预填**：仅在本人已有授权登录且明确允许操作的个人 QQ 邮箱、163、Gmail 或 Outlook 写信页预填。确认上传完成、文件名和内容正确后**停在发送前，必须由本人点击**。不登录、不代点、不按发送快捷键。
- **L4 云端或手动**：交付可下载的成品 DOCX，以及分开的收件人、主题、正文三个纯文本复制块和约 30 秒手机步骤。不能产出文件就给可直接填入五列的意见和官方空表链接，指导本人本地生成；不冒称已附文件。未授权处理联系方式时由本人本地补齐。

默认停在草稿，由本人审阅后自行发送。**禁止自动发信。** 只有在本人看过这次最终邮件及附件后，逐次明确要求“确认用我的个人邮箱把本次展示的这封邮件和这份附件发送给该收件人”，且确有已授权的个人邮箱工具时，才可代为单次发送。审阅文案、同意生成、预先授权、沉默均不算；任何内容、附件、账号或收件人变化都要重新展示并取得新确认。不得索取邮箱凭据、抄送、群发、定时投递或自动重试；结果不明先请本人查已发送文件夹，不重复提交。

## 完整技能下载与导入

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
