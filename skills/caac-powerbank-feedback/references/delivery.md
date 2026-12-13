# 按本人实际权限选择交付方式

先问本人是要文件、自行写信、网页预填，还是希望经确认后由已有工具代发。**默认交草稿，不接触邮箱。** 不为测试连账号，不查找凭据，不使用工作邮箱、他人邮箱或群聊。脚本只生成文件，没有发信命令。即使客户端具备更多能力，也不能超出本人选择的范围。

## 能加载技能，不代表能发邮件

以下链接说明客户端的工具接入点，不是对某个账号的实测或授权。MCP 只是让助手调用外部工具的协议；能访问一个 MCP 服务、能读邮件、能创建草稿、能把本地文件作为附件发出、能查已发送记录，是五件不同的事。

| 当前环境及一手说明 | 使用时先分清 |
| --- | --- |
| [Claude Code](https://code.claude.com/docs/en/mcp) | 看本会话开放的 MCP 工具及批准范围；终端能运行 Python 不代表有邮箱工具。 |
| [Codex CLI](https://developers.openai.com/codex/mcp/) | MCP 配置、工具许可、沙箱能否读取定稿文件须分别确认。不能仅凭本机装了 CLI 选择 L1。 |
| [Antigravity](https://antigravity.google/docs/mcp/) | 看启用的 MCP 服务和操作；使用 Google 账号登录 IDE 不授予 Gmail 发信权。 |
| [Cursor](https://cursor.com/docs/context/mcp) | 确认当前 Agent 暴露的工具与批准模式。远程工具未必能读取本机路径。 |
| [Windsurf / Cascade](https://docs.windsurf.com/plugins/cascade/mcp) | 核实当前版本、启用的服务和允许的工具。团队策略或只读连接可能不允许发信。 |
| [OpenClaw 技能](https://docs.openclaw.ai/tools/skills)、[工具策略](https://docs.openclaw.ai/tools)、[微信通道](https://docs.openclaw.ai/channels/wechat) | OpenClaw 在运行端加载工作区技能。ClawBot 等微信入口能收发聊天消息不等于能操作邮箱；不能把聊天发送回执当作邮件回执。只有私聊且本人明确允许时才交个人文件。 |
| [Gemini CLI](https://geminicli.com/docs/tools/mcp-server/) | 核实可用 MCP 操作、信任及授权；CLI 登录与 Gmail 授权不同。 |
| [OMP](https://github.com/can1357/oh-my-pi/blob/main/docs/mcp-config.md) | 以当前 profile 的 MCP 工具和本地执行权限为准。命令存在不表示个人账号已配置。 |
| 无本地工具的网页对话 Agent（如 [ChatGPT 连接的应用](https://help.openai.com/en/articles/11487775-apps-in-chatgpt)） | 不假设能读用户磁盘、执行 npx 或取得浏览器登录态。只输出文字或可下载文件时走 L4；有应用也要逐项核对实际动作和授权。 |

## L1 · 本人要求代发，已有个人邮箱工具

仅在**尚未尝试发送**时，才能因能力不足退回 L2、L3 或 L4。不要把降级做成重复投递。

1. 用已有的工具说明和本人提供的账号选择核实：是确定的个人发件账号；允许发送；能把最终 Word 作为实际文件附入而非网盘链接；能返回可核查的服务端结果或查本次已发送项。工具会自行重试、无法确认账号、只支持正文或仅能建草稿时，不调用发送动作。无需为此申请更宽权限。
2. 核[公告与期限](draft-summary.md)。在私密界面逐项展示发件账号、唯一收件人 `dg@caac.gov.cn`、无抄送/密送、实际主题、含签名的完整正文、唯一 Word 附件的文件名、内容和版本。核对联系区及每一行，确保不是空表或旧文件。不能用附件路径代替内容，不要把含 `X-Unsent` 的 EML 当作要投递的附件。
3. 停下等本人逐次明确确认“用这个个人账号将眼前这封邮件和这份附件发送一次”。“帮我写”“可以”“安装好了”、过往同意、工具弹窗许可均不等于本次发件授权。重新核对账号、内容和附件；有变动就停止并重新展示。**只允许一次提交给一个地址**，无自动发信、定时、批量、自动重试或备用账号。
4. 只核对本次操作对应的消息标识、发件账号、收件人、主题、附件和时间。区分已建草稿、服务端已受理、已在“已发送”核实，以及另有明确投递回执。不能把本地成功退出、受理、已发送或无退信说成对方已收、已读或采纳。无法核实就说“状态未确认，请本人查已发送或退信”，不要再发。

| 已有工具 / 依据 | 附件和结果边界 |
| --- | --- |
| Gmail MCP 或 [Gmail API](https://developers.google.com/workspace/gmail/api/guides/sending) | 须是支持发送及附件的具体工具，不能从服务名猜测。核对 MIME 附件，用返回的消息 ID 在已有读取授权下[取回该条消息](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.messages/get)核对 `SENT` 标签和附件。只有发送权时不擅自扩权。 |
| Outlook MCP 或 [Microsoft Graph](https://learn.microsoft.com/en-us/graph/api/user-sendmail?view=graph-rest-1.0) | 须有本人委托的 `Mail.Send` 和文件附件能力。`202 Accepted` 仅表示受理，不说明处理完成；在已有权限内核对“已发送邮件”中的这一封。 |
| Apple Mail MCP | [第三方实现示例](https://github.com/jakobjhartmann/apple-mail-jxa-mcp)支持指定账号及附件，不代表所有实现如此。核实该工具是打开撰写窗口还是实际提交，检查 Mail 的具体个人发件账号和已发送邮箱；只会打开窗口归 L2。 |
| [himalaya](https://github.com/pimalaya/himalaya/blob/master/src/unified/message/send.rs)、[gws](https://github.com/googleworkspace/cli/blob/main/skills/gws-gmail-send/SKILL.md)、[gog](https://github.com/steipete/gogcli/blob/main/docs/commands/gog-gmail-send.md) | 以已装版本帮助和当前个人账号为准。himalaya 的原始邮件入口需要完整可发送的 MIME，不能把草稿原样投递；gws、gog 的 Gmail 发送工具有附件参数。必须确认文件实际可读、已附入，并核对服务端结果。不要把路径、纯文本或聊天文件当附件。 |
| 已配置的个人 [SMTP](https://www.rfc-editor.org/rfc/rfc5321#section-4.2.5) 工具 | 必须支持完整 MIME 和明确发件身份。DATA 结束后的最终成功回复表示服务器接收责任，不是对方阅读证明；SMTP 本身不保证保存已发送副本。不要索取密码、授权码或令牌。 |

## L2 · 本地打开带附件的草稿

在**本次输出目录**运行对应命令。`draft.eml` 内含 UTF-8 正文与唯一附件 `意见反馈表.docx`，字节与生成时的 `feedback.docx` 一致。`X-Unsent: 1` 是客户端提示，不是强制编辑或已保存到邮箱草稿箱的保证；脚本未设置发件账号。不要因打开文件就报告“已发送”。

- macOS（[邮件](https://support.apple.com/guide/mail/send-email-messages-mlhlp1098/mac)）：`open -a Mail ./draft.eml`。若仅是阅读窗口，选“作为新邮件”类操作或新建邮件，核对账号、收件人和附件。
- Windows 命令提示符 **cmd.exe**：`start "" ".\draft.eml"`。空引号是窗口标题，由 `.eml` 的默认应用打开。[新版 Outlook 文档](https://support.microsoft.com/en-us/outlook/mail/open-eml-msg-and-oft-files-in-new-outlook-and-outlook-on-the-web)说明能打开，不保证可编辑。PowerShell 可用 `Start-Process .\draft.eml`。
- Linux，安装了 Thunderbird：`thunderbird ./draft.eml` 可先打开查看。若不能直接编辑，用下面的 `-compose` 新建写信窗口，附上 Word 并从 `email.txt` 复制正文。这是重新撰写，不是把 EML 作为附件；[Thunderbird 命令行附件测试](https://searchfox.org/comm-central/source/mail/test/marionette/test_compose_commandline.py)使用文件 URI。

```sh
uri=$(python3 -c 'from pathlib import Path; print(Path("feedback.docx").resolve(strict=True).as_uri())') &&
thunderbird -compose "to='dg@caac.gov.cn',subject='关于《中国民航局关于旅客携带充电宝乘机的规定（征求意见稿）》的反馈意见',attachment='$uri'"
```

**通用降级：** 只读、乱码、附件丢失、客户端不识别或没有文件访问权时，不要转发整封草稿。用本人个人邮箱新建空白邮件，从 `email.txt` 复制三个字段，手动附当前定稿 Word 一份。改过 Word 必须移除旧附件，重新预览新附件。关闭多余草稿；不要同时从多个客户端发送。

## L3 · 本人已登录的个人网页邮箱，只预填

只在本人明确授权操作、已登录并指定的 [QQ 邮箱](https://mail.qq.com/)、[163 邮箱](https://mail.163.com/)、[Gmail](https://mail.google.com/) 或 [Outlook](https://outlook.live.com/) 个人写信页操作。先告知预填可能触发服务商自动保存和上传附件。不得自行登录、获取会话、查看无关邮件或切换到单位账号。

核实发件人，预填唯一收件人、主题、完整正文，上传一个已审定的 Word。确认上传完成、不是云链接、名称与大小匹配，并请本人打开核对。**必须停在发送前**，交由本人点击；不点击发送、不用快捷键、不触发计划发送。无法预填或附件未确认时说明缺项，交本人补齐，不报告成功。

## L4 · 云端交付或手动填写

能生成文件且本人同意在此处理资料时，私下提供真正可下载的填好表格，另给三个可独立复制的纯文本块。标签放块外。收件人和主题如下，第三块取 `email.txt` 中“正文：”之后的**实际全文**，不要把标题、路径或操作说明混入。没运行脚本时，可用下方不含个人资料的简短正文，由本人自行补署名。

收件人

```text
dg@caac.gov.cn
```

主题

```text
关于《中国民航局关于旅客携带充电宝乘机的规定（征求意见稿）》的反馈意见
```

正文

```text
中国民用航空局运输司：

您好！我对旅客携带充电宝乘机的规定征求意见稿提出的修改建议及理由，详见随附的《意见反馈表》。感谢审阅。
```

**手机或网页约 30 秒：** 保存并打开 Word → 用个人邮箱写信 → 复制上述三项 → 选回形针，从文件中只附填好的 Word，等上传完成 → 核对收件人、正文、附件和期限，由本人决定是否发送一次。

没有文件生成能力时明确说“尚未生成附件”，交付按行整理的条款、原文或摘要、建议和依据；请本人将其填到[官方空表](https://www.caac.gov.cn/HDJL/YJZJ/202612/P020261211592900745446.docx)，或按[本地生成说明](https://github.com/jiwangyihao/caac-powerbank-feedback-skill#readme)生成后再附。不虚构下载链接、已上传状态或回执。
