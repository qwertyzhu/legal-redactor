---
name: legal-document-redactor
description: "Local-first Chinese legal document redaction (脱敏/去标识/匿名化/隐名). Use when the user asks to redact, anonymize, de-identify, strip PII, 脱敏, 去标识, 匿名化, 隐名, seal/party cover-up, or prepare filings/AI uploads. Do NOT use for general contract drafting, legal research, citation lookup, or non-Chinese PII pipelines."
---

# 法律文书脱敏

## 安装与检查

SkillHub 1.0.10 对应 CLI 0.19.1。市场 ZIP 和 GitHub 的 `.skill` 均包含命令行程序、配置和网页版。解压后进入同时含 `SKILL.md` 和 `pyproject.toml` 的目录，使用 Python 3.10 或更高版本。建议先用 `python -m venv .venv` 创建虚拟环境，macOS / Linux 用 `source .venv/bin/activate` 激活，Windows PowerShell 用 `.\.venv\Scripts\Activate.ps1` 激活。

```bash
python -m pip install .
legal-redactor --version
legal-redactor doctor
python scripts/self_test.py
```

首次安装会下载 Python 依赖。只复制了 Agent 技能目录的用户，可安装[同版本 GitHub Release](https://github.com/qwertyzhu/legal-redactor/releases/tag/v0.19.1) 中的 `legal_redactor-0.19.1-py3-none-any.whl`。从源码开发时，在仓库根目录运行 `python -m pip install -e ".[dev]"`。虚构文书处理前后的字段对照见[随包示例](README.md)。

## 本地脱敏

本地一次扫完。模型不要打开原文，不要通读文书，不要先写实体表。

```bash
legal-redactor redact INPUT.docx --mode ai -o OUTPUT.docx
```

`--mode ai` 已经会自动替换带标签的姓名、单位、住址、书名号作品、作品名称、剧名、昵称和抖音号。出证把 `ai` 换成 `production`，当事人、作品和账号会留下。

命令结束只看 `handoff:`：

- `handoff: 无待补实体。到此停止` — 可以交付，停止。
- `handoff: 只把下面几条补进 entities.json` — 只把那几条追加进 `entities.json`，再跑同一条命令。
- `handoff: 以下疑似姓名与合同方姓名或正文用语重合` — 向用户提示人工区分姓名和条款用语；不要全局替换或交付。
- `handoff: status=FAIL 不得交付` — 退出码同时是 2。残留在 `handoff:` 或 `residual` 文件里，补表补不掉的说明是规则没接住，不要交出去，也不要当成「没有待补」放行。

不要打开脱敏稿、audit 或 ledger 核对清单。

## 先选模式

| 模式 | 去向 | 行为 |
|---|---|---|
| `ai` | 在线模型 / 可外传笔记 | 激进：姓名单位案号证件联系方式等 |
| `production` | 法院 / 对方 | 保留当事人与案号；去掉证件/手机/邮箱/账号/信用代码/车牌/不动产权证等 |
| `publish` | 公众号 / 对外改写 | 全体自然人张某，地址收到县区，金额模糊 |
| `judgment-online` | 裁判文书上网 | 按法释〔2016〕19号保留指定信息，第八条人员须标注 `role: article8` |

`redact` 和 `verify` 都接受 `--mode ai` 和 `--mode production`，也接受对应的同名 `--profile`。另外三套配置使用 `--profile publish`、`--profile judgment-online`、`--profile minimal`。每条命令选一种写法，校验沿用脱敏时的配置。

```bash
legal-redactor redact INPUT.docx --profile publish -o OUTPUT.docx
legal-redactor verify OUTPUT.docx --profile publish --strict
legal-redactor redact INPUT.docx --profile judgment-online -o OUTPUT.docx
legal-redactor verify OUTPUT.docx --profile judgment-online --strict
```

**禁止**把 `ai` 产物当起诉材料。**禁止**把 ledger（原文→替身）贴进在线对话。

## 一条命令

上面那条就是全部。只有 handoff 点名的漏网，才补 `entities.json`。无书名号、也没有任何「作品名称 / 剧名 / 昵称 / 抖音号」标签的，规则仍然接不住。

## 一案一份，不要每份重写

同一案件多份材料放在一个目录，并留一份 `entities.json`（没有就先不写）。给模型前，把规则接不住的写进去：没有书名号的作品名和系列名、APP、网站、店铺、开发者、账号昵称。交法院时这些不要写，它们是证据。

```bash
legal-redactor redact 案件目录 --mode ai --auto-confident -o 案件目录/out
```

目录里有 `entities.json` 时才统一替身，全称和简称跨文件共用一个。没有这份文件时各文件单独脱敏，避免把无关文书收成同一人；确是同一案又还没写实体表时，加 `--unify`。账本和 `entities.consistent.json` 写在 `案件目录/.redactor/`，不要和 `out/` 里的脱敏稿一起外发。

单份文件若旁边或当前目录有 `entities.json`，会自动用上。在线回复里的替身仍用 `restore`，ledger 不上传。

## 网页版模式 (Web UI)

```bash
legal-redactor web
```

- 自动打开 `http://127.0.0.1:8765`，100% 本地运算 (127.0.0.1)，零数据外发
- 主打 **PDF（自动识别矢量文字层 / 扫描件图片，支持视觉涂黑）** 与 **Word (.docx)**
- 支持拖拽上传、即时预检、模式选择、下载脱敏文档、审计报告与账本
- 内置**纯文本即时洗稿**与**AI 回答当事人反向还原**
- 免安装 Python 时，可双击解压包根目录的 `legal-redactor.html`，或使用同版本 GitHub Release 的同名附件。文档在浏览器内处理。PDF 和 DOCX 功能首次使用时需联网加载前端库，全程断网时可使用已装好依赖的 CLI 或本地 `legal-redactor web`。

- 扫描件 PDF 没有文字层（或属于整页扫描图叠加文字层的双层 PDF）时，不要对 PDF 直接跑 `redact`，`ai` 模式会直接拒绝；也不要把原 PDF 交给模型。`redact-scan` 只涂证件号和电话，姓名和公章仍在图上，不能代替。

```bash
legal-redactor ocr scan.pdf -o workdir/
legal-redactor redact workdir/ocr.normalized.md --mode ai --auto-confident -o workdir/ai.md
legal-redactor verify workdir/ai.md --mode ai --strict
```

`ocr` 打印的 `uncovered:` 是几乎没读出中文的页，等于没处理。给模型只交 `ai.md`，并说明这些页码。`verify` PASS 只说明已识别的文字过了。细节见 [references/scanned-pdf.md](references/scanned-pdf.md)。

可选：

- `--profile publish` — 公众号 / 对外改写（全体自然人张某、地址到县区、金额模糊）。这不是裁判文书上网
- `--profile judgment-online` — 裁判文书上网（法释〔2016〕19号）：保留当事人、出生日期、案号、统一社会信用代码、律师姓名和执业证号、审判人员；地址收到县区。第八条人员在 entities.json 写 `"role": "article8"`，不写 replacement
- `--profile minimal` 只去证件手机邮箱账号；`legal-redactor profiles` 列出全部
- `--allowlist FILE` / 项目内 `.redactor/allow.txt` — 必须原样保留（法院、法条、当事人自定义）
- `--keep-categories` / `--extra-categories` — 结构性类别微调
- `--preserve "原文"` — 单段保留
- 整方遮挡扫描件：见 [references/party-redaction.md](references/party-redaction.md)
- 扫描件 OCR / 涂黑：见 [references/scanned-pdf.md](references/scanned-pdf.md)
- 审判人员姓名：`ai` 默认替换（审判人员 + 法院 + 案由可以定位判决）。`production`、`publish`、`judgment-online` 默认保留。`ai` 里要留某一个人，用 `--preserve` 或 allowlist。
- docx 修订默认接受；要保留修订用 `--revisions keep-and-redact`。内嵌图片告警 `IMAGE-PII` 必须处理；`seal-draft` 与 NER 只给草稿/疑似，须人工确认。
- 页眉、页脚、脚注、尾注和批注正文会扫，批注作者改成「作者」。域代码（文件名、交叉引用）不替换，看到 `DOCX-FIELD` 就要看一眼；页码域忽略。
- 400/800 和带空格的座机按电话去掉。证据链接保留；链接里的账号密码、token，以及给模型时的提取码，会去掉。整段网址要去掉才加 `--extra-categories url`。大写金额只在前面是工资、月薪、存款、余额时改成量级，索赔和报酬保留。MAC 与 IP 一样去掉。台胞证必须带「台胞证」标签才识别。
- 判决书、裁定书 PDF 里当事人全称常被排版折到下一行。工具按字符级匹配把跨行的名字一起去掉（0.18.1），跨行或并列的「以下简称」（如「以下简称甲方或星澜公司」）也会自动与全称共用替身（0.19.0）。补完 `entities.json` 后仍报 `unreplaced_entity` 的，先看是不是同一名字的另一种写法（带/不带行政区划前缀、被截断的片段）。
- 本机 Ollama 识别：见 [references/ollama.md](references/ollama.md)
- CLI 速查：见 [references/cli-cheatsheet.md](references/cli-cheatsheet.md)

## 校验与交付

```bash
legal-redactor verify OUTPUT.docx --mode ai --strict
```

`verify` 的 mode/profile、keep/extra、allowlist/preserve 必须与 `redact` 一致。退出码：0=PASS、1=WARN（仅 `--strict`；不加时 WARN 也是 0，**不要**用不带 `--strict` 的退出码判断能否交付）、2=FAIL。

- **FAIL**：`- 类别: 原文` 是确定泄漏（结构性号码，或 `unreplaced_entity`＝计划替换的原文仍在输出里）。修好重跑，不能交付。
- **WARN**：`? 类别: 原文 (nl_residual:…)` 是 `ai` 输出里**仍在**的疑似人名/单位/地址（`redact` 结束时也会打印同一清单）。该脱的写进 `entities.json`，该留的写进 `--allowlist`，重跑直到 `--strict` 通过；`?` 后为低置信号码的（如 Luhn 不过的长数字），逐条问用户。
- 只读这份清单和 `*.audit.md`，不必通读全文；清单为空也不等于没有漏网的无锚点人名（见不可妥协第 4 条）。

在线 AI 回复里带着替身时，用本地 ledger 还原（ledger 永不外传）：

```bash
legal-redactor restore AI_REPLY.md --ledger LEDGER_PATH -o AI_REPLY.restored.md
```

`LEDGER_PATH` 见 `redact` 输出的 `ledger:` 行或输出旁的 `*.ledger-path.txt`。

交付清单：

- [ ] 模式与去向一致；格式与输入相同
- [ ] `verify --strict` 退出码 0（或 WARN 项已逐条与用户确认）
- [ ] 抽查当事人姓名（按预期保留或去掉）；法条/法院未被误脱
- [ ] ledger 未上传任何地方
- [ ] 反推三问：无残留可识别信息？上下文组合反推不出当事人？未过度脱敏？

旁路产物：单文件的 `*.audit.md`、`*.residual.json`、`*.suspects.json` 在工作目录；ledger 默认在 `~/.legal-redactor/ledgers/<hash>/`（0600）。目录脱敏的账本和统一表在 `案件目录/.redactor/`，不要放进 `out/`。高敏事项加 `--ledger-encrypt`（口令放 `LEGAL_REDACTOR_LEDGER_PASS`）。

## 去向再核对

`verify --strict` 通过之后仍要看去向：

- 给在线模型：没有标签的作品名、系列名、APP、网站、店铺、开发者主体。带了「作品名称 / 剧名 / 昵称 / 抖音号」的，这一遍已经去掉。交法院时作品名和链接留着，它们是证据。`--mode production` 不会删。
- 上网稿用 `judgment-online`。第八条只包括家事与继承的当事人、刑事案件被害人及其法定代理人、证人、鉴定人、未成年人及其法定代理人。工具不判断案由。

## 不可妥协

1. 只处理**本地副本**，不覆盖唯一原件。
2. 输出后缀与输入一致。
3. 扫描件视觉涂黑必须人工翻页。
4. 结构性 PASS ≠ 自然语言已完美匿名。
5. 规范基线见 [references/redaction-standards.md](references/redaction-standards.md)。

实体模板：[references/entities.template.json](references/entities.template.json)、[references/entities.court-style.template.json](references/entities.court-style.template.json)。方法论：[references/methodology.md](references/methodology.md)。
