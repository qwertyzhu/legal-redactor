# Changelog

## Unreleased

## 0.19.2 - 2026-12-01

SkillHub `legal-document-redactor@1.0.10` 对应 [GitHub 标签 v0.19.2](https://github.com/qwertyzhu/legal-redactor/releases/tag/v0.19.2)。市场 ZIP 中的 Apache 许可证与版权声明分别使用 `LICENSE.txt` 和 `NOTICE.txt`，符合平台的文本文件命名要求，保留原文。ZIP 随附本版 CLI、网页版、实体规则和虚构文书自检。

## 0.19.1 - 2026-12-01

[GitHub 标签 v0.19.1](https://github.com/qwertyzhu/legal-redactor/releases/tag/v0.19.1)。该版市场候选 ZIP 因无扩展名的版权声明被 SkillHub 拒收，发布包命名在 0.19.2 中修正。

- SkillHub ZIP 和 Agent 的 `.skill` 随附同一提交的 Python 源码、配置、安装元数据和单文件网页版。解压后运行 `python -m pip install .`。增加虚构文书在 AI、出证两种去向下的字段对照。
- 实体表 schema 补齐第八条人员、审判人员、账号、MAC、网址、提取码和公证书号等字段。发布测试核对示例模板、引擎结构类别、两种去向的严格校验和 `verify --entities`。
- 本次发行同时包含 0.19.0 之后已合并的 PDF 表单与折行姓名处理、隐藏字段的脱敏和还原、加密账本一致性及 Word 文档处理修复。

- 修复同一进程并发脱敏 DOCX 时，跨修订边界警告可能出现在其他文档的问题。
- 修复 `ai` 和 `publish` 漏掉「乙方：姓名」「乙方签字：姓名」等自然人合同方字段的问题；严格校验会提示此类残留。出证与裁判文书上网配置仍保留当事人。
- 修复文字层 PDF 还原时，原值比占位符长而导致邮箱、银行账号被清空的问题。

## 0.19.0 - 2026-11-22

修复纯前端 PDF 白块假脱敏、目录统一替身破坏 `production` 边界、PDF 子串叠印及双层扫描件盲区，并补齐现代简体姓氏、合伙企业/个体户、新能源车牌与公证书号。

- **纯前端 HTML 版真脱敏改造**（`docs/index.html` / `legal-redactor.html`）：PDF 导出不再在原 PDF 文字流上画白矩形遮挡，改为 `pdf.js` 2x Canvas 像素栅格化涂抹后写入全新空白 PDF，底层原文字流零残留；同时提供脱敏 `.md` 纯文本一键下载供大模型使用。DOCX 改为 `DOMParser` 跨 run 原位替换并清理修订与 `docProps` 元数据。
- **目录 `--unify` 严格遵守模式边界**：`unify_directory` 复用 `build_plan` 规则，`production` 目录脱敏不再误删案号、法官姓名、证据链接和 Luhn 未过的订单编号；跨文件自动联动「以下简称」。
- **PDF 文字层去重与双层扫描件拦截**：映射同时含全称与后缀子串（如「北京星澜网络科技有限公司」与「星澜网络科技有限公司」）时不再叠印重影；含整页扫描图的双层 PDF 在 `ai` 模式下直接拦截，防止透明文字层替换后图上姓名与公章外泄。
- **本地网页服务 (`legal-redactor web`) 修复与加固**：支持 `publish` / `judgment-online` / `minimal` 全部 profile；修复初次加载漏勾选隐去审判人员；拦截 `ai` 模式下的扫描件视觉涂黑；新增 `Host` / `Origin` 防护与临时目录自动过期清理。
- **知产与民商事实体扩充**：补齐 40+ 个现代高频简体姓氏（肖、付、闫、代、兰、芦、岳、覃、涂、牟等）及少数民族间隔号姓名；组织后缀新增合伙企业（有限合伙）、工作室、商行、经营部；车牌支持 8 位新能源绿牌；新增公证书号（`ai` 去除、`production` 保留），案号兼容六角括号、2016 前内嵌括号及仲裁案号，并对多案号按序号区分；跨行及并列「以下简称」自动联动。
- **OCR 与文档细节**：`ocr` / `redact-scan` / 内嵌图扫描支持优先调用本机 `RapidOCR`（`pip install 'legal-redactor[ocr]'`），无须手装系统 Tesseract；`production` 模式保留 DOCX 外部证据超链接并自动剥离链接内敏感参数；单文件 `verify` 同步扫描 DOCX 删除线修订；修复 `.githooks/pre-commit` 管道子进程失效问题。

## 0.18.2 - 2026-11-03

仅脱敏与守卫，行为无变更；发布物里不再带真实当事人名称。

- **发布物不再含真实客户/对手方名称**：源码注释、`skills/legal-document-redactor/SKILL.md`、CHANGELOG 与测试里出现的真实公司全称统一改为虚构名（云帆 / 星澜 / 云海 / 朗岳）。0.18.1 的 wheel、sdist、skill 包与 skillhub zip 携带过这些名称，本版已从全部附件中清除。
- **公开树守卫**：`tests/test_public_safety.py` 新增 `test_public_org_names_are_fictional`，仓库里出现的任何企业名必须带虚构标记（测 / 例 / 某某 / 云帆 / 星澜 / 云海 / 朗岳）或是 X/Y 占位，否则 CI 失败。防止再出现真实客户或对手方名称。

## 0.18.1 - 2026-11-02

`handoff:` 不再在 FAIL 时让人停手；判决书 PDF 里被排版折行的当事人全称真的会去掉。

- **`handoff:` 与状态一致**：残留扫描没通过时不再打印「无待补实体。到此停止」，改为 `handoff: status=FAIL 不得交付` 并列出仍在输出里的原文（目录模式带文件名）。按 SKILL 只读 handoff 的 agent 之前会在 FAIL 稿上停手。
- **跨行的名字会去掉**：`Page.search_for` 只在一行内匹配，判决书把「西安云海数 / 字娱乐发行股份有限公司」折成两行时，全称原样留在输出里，`entities.json` 补多少都没用。现在按字符位置匹配跨行出现，逐行涂掉并把替身写回第一行。实测真实判决书 8 页：补 5 个实体后由 FAIL 转 PASS。
- **补表循环会收敛**：已被计划替换的名字，其截断写法或加长写法不再重复出现在 `handoff:` 待补里（原先「北京朗岳网络科技有限公司」和「朗岳网络科技有限公司」两个写法来回跳）。
- **角色词不再当人名残留**：`法定代表人：` 后跟 `，董事长。`（替身被画到别处后常见）不再把「董事长 / 律师 / 总经理」报成 person WARN。
- **台胞证不再降级成电话**：`台湾居民来往大陆通行证（台胞证）号：0123456789` 原先按 10 位座机替换成 `[电话]`，现在按 `[通行证号]`；`台胞证` 标签后可带括号注释与「号」。
- **production 的 handoff 不再劝人补当事人**：`production` 明确写出当事人、律师、地址、作品名、账号按设计保留，不要为它们补 entities（原先列出 15 条待补）。
- 简称（「星澜公司」「云海公司」）目前只在同一行内联动；跨行折开的「以下简称」仍认不到，`ai` 稿交出去前人工核一眼。

## 0.18.0 - 2026-11-02

同一次本地扫描多认几类带标签的信息，模型不用再读全文。

- `--mode ai` 默认自动替换高置信实体，不必再写 `--auto-confident`。不要自动替换时加 `--no-auto-confident`。
- 带冒号的姓名、著作权人、权利人、制片人，以及拉丁字母姓名，会替换。`作者认为` 这种论证用语不替换。
- `作品名称 / 剧名 / 片名 / 软件名称` 后面的名字，连同后文不带标签的重复，给模型时去掉。出证保留。
- `抖音号 / 快手号 / 昵称 / UID` 给模型时去掉。出证保留。
- 命令结束打印 `handoff:`。没有待补就停止；有待补只列那几条。不要为此打开原文。

## 0.17.0 - 2026-11-02

给模型用的稿子不再为了脱敏丢掉案件本身。

- 证据链接默认保留。链接里的账号密码、token 会去掉；手机号、证件号仍去掉。整段网址只有 `--extra-categories url` 才替换。
- 给模型时去掉提取码。出证保留，提取码是侵权证据。
- 大写金额只在工资、月薪、存款、余额前改成量级。索赔、标的、报酬保持原文。
- 目录里有 `entities.json` 才统一替身。没有这份文件时各文件单独脱敏，避免无关文书被收成同一人。同一案还没写表时用 `--unify`。

## 0.16.0 - 2026-11-02

一案一份实体表。目录脱敏不再把账本和脱敏稿放在一起。

- 目录 `redact` 默认先统一替身。不要统一时加 `--no-unify`。
- 自动使用旁边、上一级或当前目录的 `entities.json`。显式 `--entities` 仍优先。
- 未指定 `--work-dir` 时，目录的账本和 `entities.consistent.json` 写到 `输入目录/.redactor/`。输出目录只有脱敏稿。
- 批量跳过 `entities.json`、账本和 `.redactor/` 里的文件，避免把原文再脱敏进交付目录。

## 0.15.0 - 2026-11-02

补上离线脱敏工具里还缺、而本仓库规则能确定性做掉的几类。不改成逐条勾选才导出。

- 400/800 客服号、座机号码中间的空格（`010-1234 5678`）按电话去掉。
- 带「台胞证」标签的通行证与港澳通行证同一类。
- MAC 地址与 IP 一样去掉。`http(s)` 网址只在 `ai` 去掉；`production` 和 `publish` 保留（证据或出处）。没有协议头的网址仍要手写 entities。
- 大写金额（「壹佰贰拾万元整」）只在会模糊金额的 `ai` / `publish` 改成量级。出证和裁判文书上网不改金额，也不改日期。
- Word 域代码若不是页码/日期，导出时告警 `DOCX-FIELD`。页眉、页脚、脚注、尾注、批注正文仍会扫。

- **本地网页版 (`legal-redactor web`)**：127.0.0.1:8765，无新增 pip 依赖。PDF / Word 拖拽、预检、审计与账本下载，以及纯文本洗稿、AI 回复反向还原。
- **纯前端单页 (`docs/index.html`)**：不装 Python 也能做纯文本脱敏和还原。Release 附带 `legal-redactor.html`。

## 0.14.2 - 2026-10-24

扫描件不能再被当成已经脱敏完。书名号里的协议、合同不再当成作品。

- 没有文字层的 PDF，`redact` 直接拒绝。先 `ocr`，再对 `ocr.normalized.md` 做 `redact`。给模型只交脱敏后的文字，不交原 PDF。
- `ocr` 把几乎没读出中文的页标成 `uncovered`。这些页等于没处理。`verify` PASS 只覆盖已识别的文字。
- `redact-scan` 只涂证件号和电话。姓名和公章仍在图上，不能代替给模型的文字路径。
- 书名号内以「协议」或「合同」结尾的名称不再换成「某作品」。法条仍保留。作品名如果恰好以这两个词结尾，也会留下来，需手写 entities。

## 0.14.1 - 2026-10-24

扫描件 OCR 之后的三类漏换和误换。

- 单位名从后缀向左切到「被授权方 / 授权方 / 被许可方」等角色词，只换名称本身。
- 「人民法院 / 律师事务所 / 出版社」前面若是条款用语（的、向、协议、签署等），整句保留。
- 「纳税人识别号」「统一社会信用代码」后面带空格的号码按统一社会信用代码替换。
- 「联系人：，姓名」这种角色词和姓名之间的逗号不再挡住人名。

## 0.14.0 - 2026-10-24

把「对外改写」和「裁判文书上网」拆开。给在线模型的默认结果不再保留审判人员姓名。

- **`publish` 不再自称裁判文书上网。** 行为不变：全体自然人「张某」、地址到县区、金额模糊，用于公众号和对外改写。
- **新 profile `judgment-online`。** 按法释〔2016〕19号第八至十一条（2026-10-24 经 pkulaw 核对）：保留当事人、出生日期、案号、统一社会信用代码、律师姓名与执业证号、审判人员；带标签地址收到县区。工具不判断案由。第八条人员在 entities.json 写 `"role": "article8"`，按第九条生成「张某」，同姓编号「张某1」「张某2」。证人不再因第三人规则被替换。
- **`ai` 默认替换审判人员姓名**（`--mode ai` 与 `--profile ai`）。`production`、`publish`、`judgment-online`、`minimal` 仍保留。`verify --profile` 带上该 profile 的 keep/extra 和法院人员开关。
- **执业证号不当事账号。** 紧挨「执业证号 / 执业证 / 律师证号」的 16–19 位数字不再按银行卡替换。
- Skill 与规范对照表按上述去向改写。GitHub 上的 `skills/legal-document-redactor/SKILL.md` 可直接发给别人。

## 0.13.0 - 2026-10-17

用接近真实的判决书、合同和 Word 文件实测后修掉的泄漏与误改。重点：0.12.0 的「一条命令」在判决书上会漏当事人全称，而校验报不出来。

- **单位名不再吞句**：判决书正文「原告X公司（以下简称X）与被告Y公司」、「被告Y公司于…赔偿原告X公司」原先被识别成一整串，结果两家当事人的真实全称和简称原样留在 `ai` 输出里，判项原文反被整句替换成「某单位D」。现从每个单位后缀向左找边界（角色词、以下简称、与/及、标点），只取名称本身；找不到边界的长串只列入疑似、不自动替换。
- **简称无引号也联动**：「（以下简称星河公司）」与全称共用替身（原先只认带引号的写法）。
- **人名误报**：「第三人陈述」「被告明知」「原告方面」「原告经济损失100000元」不再把「陈述 / 明知 / 方面 / 经济损失」当人名全文替换。无冒号写法要求名字后紧跟标点，四字名须为复姓。
- **叙述中的人名**：证人 / 案外人 / 亲属 / 员工 / 股东等关系词后的人名（「证人王某某出庭作证」「其表弟周某某实际运营」）进入识别；亲属类 `production` 下仍保留，证人沿用第三人规则。
- **账号**：「账号6222…」「账号为…」无冒号写法、表格中「收款账户 | 号码」分栏写法按标签识别（对公账号无 Luhn 校验位，原先只报低置信 WARN、默认退出码 0 即放行）。
- **校验能看见名字了**：
  - 计划替换的原文仍出现在输出里（PDF 跨行、修订边界等）→ `unreplaced_entity`，**FAIL**；
  - `ai` 模式 `redact` / `verify` 列出输出中仍在的疑似人名 / 单位 / 地址 → **WARN**（法院人员默认不算；`production` 保留当事人是本意，不报）；
  - `verify` 新增 `--allowlist` / `--preserve` / `--redact-court-staff`，与 `redact` 一致；`redact` 结束时直接打印残留清单；批量模式显示真实 PASS/WARN/FAIL。
  - SKILL 的校验命令改为 `verify --strict`：旧写法 `verify … && echo PASS` 会把 WARN 当 PASS。
- **DOCX 格式**：实体被 Word 拆成多个 run（如「陈|建国」「138|12345678」）时逐 run 原位替换，不再把整段塞进第一个 run（原先常把整段刷成粗体）；文本框里的段落单独处理。
- **文本换行**：`.txt` / `.md` 等输出保留输入的 LF / CRLF（原先在 Windows 上 LF 一律被改成 CRLF）。
- **还原不再猜**：一个替身对应多个不同原文时（如两笔金额都成「数十万元」），`restore` 不再取第一个，保留替身并告警；全称与简称共用的人名 / 单位替身照旧还原为全称。
- **publish / 法院式替身**：同姓不同人不再都成「张某」，按法释〔2016〕19号第九条第二款编号「张某1」「张某2」。
- **Skill 脚本**：`self_test.py` 在中文 Windows（GBK 控制台）上不再崩溃，并新增判决书句式用例；`ollama_entities.py` 读 docx 改用 CLI 同一提取器（含表格、页眉页脚），非法 JSON 重试，仍失败则报错并另存 `.partial.json`（原先静默跳过整块）；`ollama_setup.py` 在 Windows / Linux 上能读到内存（原先恒为 0 GB 而误判「内存不足」）。
- **文档**：规范对照表删去「车牌号、不动产权证号工具不识别」的过时说法并重写盲区清单；方法论补全 14 个结构类别；修正指向不存在的 `references/ocr.md`。
- 回归语料新增 `judgment_narrative`（旧版在该样例上漏 7 项）；新增 `tests/test_v013_fixes.py`；`evals.json` 扩到 23 条。

## 0.12.0 - 2026-10-14

P2：可选 NER、图片 OCR、公章草稿、docx 修订模式、Agent 入口。叠加在 0.11.0（P1）之上。

- **规则修复**：`审判长/审判员/人民陪审员/书记员/法官助理/执行员` 后的人名识别为 role=court_staff，**所有 profile（ai/production/minimal/publish）默认保留**，需要时用 `--redact-court-staff` 或 profile 键 `redact_court_staff: true` 改为替换；`受X委托 / 接受X的委托` 识别委托人；组织名去掉「本所受」等前缀。语料：孙测五（受托当事人）转为 must_remove，赵测审（审判长）改为 must_keep。
- **可选 NER**（`pip install 'legal-redactor[ner]'`，选 LTP：比 HanLP 小）：抓无角色词锚点的人名（如「小明」）。**只进 suspects，永不自动替换**；未安装时静默返回空。`LEGAL_REDACTOR_NER=ltp|hanlp|off`。
- **内嵌图片 OCR**（需 Tesseract + chi_sim）：文字层 PDF 中的图片复用扫描件路径 OCR，结构性号码与已确认实体处像素涂黑；docx `word/media/*` OCR 后逐图告警 `IMAGE-PII`（图片不改，提示替换）。`--ocr-images auto|on|off`，缺 Tesseract 时 auto 只告警。
- **公章草稿**（`pip install 'legal-redactor[vision]'`）：`legal-redactor seal-draft IN.pdf` 用 OpenCV Hough 找红色圆章，输出 party-spec 格式区域草稿，不做任何遮挡。
- **docx 修订**：`--revisions accept|reject|keep-and-redact`，默认 accept（原行为）；keep-and-redact 保留 w:ins/w:del 并脱敏其中文字（含 w:delText），作者照旧匿名。目录 verify 同时扫描修订内文字。
- **`legal-redactor doctor`**：查看 Tesseract / OpenCV / NER 是否可用。
- **AGENTS.md** 指向 SKILL.md；Codex plugin 版本对齐 0.12.0。

## 0.11.0 - 2026-10-14

P1：ledger 加固与还原、脱敏等级配置、审计报告、回归语料、单一入口。叠加在 0.10.9（P0）之上。

- **ledger 默认移出输出目录**：写到 `~/.legal-redactor/ledgers/<hash>/ledger.json`（目录 0700、文件 0600；`LEGAL_REDACTOR_LEDGER_ROOT` 可改根目录），输出旁只留 `*.ledger-path.txt` 指针。`--ledger PATH` 指定位置，`--ledger-beside-output` 恢复旧行为。显式传 `--work-dir`（API 的 `work_dir=`）和批量目录模式仍写在旁边，以兼容 `unify`。
- **`--ledger-encrypt`**：可选安装 `pip install 'legal-redactor[crypto]'`；口令取 `LEGAL_REDACTOR_LEDGER_PASS` 或 `restore --ledger-password`。只写 `ledger.json.enc`，不留明文。
- **新命令 `restore`**：用本地 ledger 把在线 AI 回复里的替身还原为原文（txt/md/docx/pdf），替身→原文按最长优先，一个替身对应多个原文时告警。
- **`--profile`**：内置 `ai` / `production` / `publish`（裁判文书上网式：张某、住址到区县、金额模糊）/ `minimal`（只去证件、手机、邮箱、账号）。`legal-redactor profiles` 列出。`--mode` 照旧可用，等价于同名 profile 的类别。
- **审计报告**：每次 `redact` 生成 `*.audit.json` / `*.audit.md`：逐条替换的类别、置信度、规则、文档部件、段落号、前后 10 字上下文；残留风险统计（长数字串、书名号、日期、自然语言疑似、低置信结构性）。状态 PASS / WARN / FAIL。
- **verify 三级**：PASS 退出 0；WARN 默认退出 0、加 `--strict` 退出 1；FAIL 退出 2。`--json` 单文件也可用。目录 verify 自动跳过 ledger / audit 等旁路文件；修复 P0 引入的目录 verify 参数错误。
- **回归语料**：`tests/corpus/` 起诉状、判决书、合同、律师函、负例（法条、法院、订单号、校验失败代码）；CI 断言召回率 ≥ 0.95、保留率 = 1.0。`evals.json` 扩到 19 条。
- **单一入口**：`scripts/redact_cli.py` 在包未安装时给出安装命令并以退出码 3 结束；`redact` / `verify` / `restore` / `profiles` 支持 `--json`。
- **软开关**：`--preserve-hyperlinks`（docx 外链）、`--preserve-bookmarks`（PDF 书签，标题不脱敏）。

## 0.10.9 - 2026-10-14

P0 硬化：白名单与法条保护、扩充结构性类别、校验位置信度、规则修复、docx/PDF 元数据清理、Skill 精简。

- **白名单**：内置法院/法条种子表 `references/allowlist.default.txt`；支持 `--allowlist FILE` 与 `.redactor/allow.txt`。书名号匹配法条形态或后接「第X条」时不再当作品名脱敏。
- **新结构性类别**：passport、hk_mo_permit（需标签）、plate、property_cert、wechat_qq（需标签）、ip、birth_date（`…日出生` 或出生日期标签）。`production` 默认去掉车牌与不动产权证号（法释〔2016〕19号）。
- **校验位**：身份证 / 银行卡 Luhn / 统一社会信用代码 GB 32100。身份证校验失败仍替换但标 medium；信用代码无标签且校验失败、银行卡无前缀且 Luhn 失败 → 只进 suspects，不自动替换。
- **规则修复**：角色词后冒号可选（「法定代表人李测强」）；地址前缀补「住/现住/户籍地/经常居住地」；组织名去掉「开户行/甲乙方」前缀；案号占位符保留「民终/民初」等审级。
- **元数据**：docx 清理 app/custom、作者/rsid、mailto/外链 rels，并对 media/OLE 告警；PDF 删除 XMP、书签、表单、批注与附件。
- **Skill**：SKILL.md 压到短入口；Ollama / 整方 / 扫描件 / CLI 速查迁到 `references/`；版本对齐 0.10.9。

## 0.10.8 - 2026-10-02

仅 Skill 与文档；Python 包不变（仍为 0.10.7）。

- SKILL.md 描述与 README（中英文）补齐自 v0.10.3 起的新能力：选择性脱敏、本机 Ollama 识别、规范基线、self_test 自检；安装命令指向最新 wheel 并写明「Skill 与包一起换」的升级规则。
- 统一表述：工具全程在本机运行，可选的只是「实体识别用在线 Agent 还是本机 Ollama」；去掉「全本地脱敏 / 本机脱敏 / 离线脱敏」等易误解说法。

## 0.10.7 - 2026-10-01

修复包的真实漏检，并补齐 Skill 回归测试。Python 包 0.10.2 → 0.10.7（跳号对齐 Skill 版本）。

- **修复（包）**：邮箱检测改用字符集 lookaround。原正则的 `\b` 把中文字符视为单词字符，导致「邮箱zhang@example.com」这类中文标签紧贴邮箱的写法漏检，且残留扫描误报 PASS。新增回归测试 `test_email_adjacent_to_chinese_label`。
- 新增 `skills/legal-document-redactor/scripts/self_test.py`：Skill 安装自检/回归套件，虚构数据端到端覆盖双模式、指哪打哪、裁判文书式替身、verify 退出码、Ollama 链路（无 Ollama 自动 SKIP）；退出码可用于 CI/Agent 判断。

## 0.10.6 - 2026-10-01

仅 Skill 文档；Python 包不变（仍为 0.10.2）。

- SKILL.md 新增「本机 Ollama 的运行规则」：按输入类型分流（文字层→只需文本模型；扫描件给 AI→Tesseract+文本模型；扫描件涂黑→Tesseract 坐标，视觉模型不参与）；明确实体识别永远用文本模型，视觉模型仅作可选 OCR 增强（出文字不进坐标链路）；公章/签名区域仍人工圈定；补 Ollama 网络边界自检（仅监听 127.0.0.1）。

## 0.10.5 - 2026-10-01

仅 Skill 增强；Python 包不变（仍为 0.10.2）。

- 新增 `scripts/ollama_setup.py`：本机 Ollama 路径的只读环境检测——未装 Ollama 时按设备内存（Apple Silicon 统一内存分档：≥32GB→12-14B / 16-31GB→7-8B / <16GB→4B 勉强或建议用在线 Agent）打印安装与模型推荐命令；已装则列出模型并标出实体识别首选。支持 `--json` 供 Agent 判断。
- SKILL.md 明确识别方式选择时机：默认用在线 Agent，仅在用户要求用本机模型/Ollama 或文书明显高敏时询问一次；首次配置分流（已装→选模型，未装→按设备推荐，征得同意后安装）。

## 0.10.4 - 2026-10-01

仅 Skill 增强；Python 包不变（仍为 0.10.2）。

- 新增 `scripts/ollama_entities.py`：本地 Ollama 模型识别自然语言实体，产出 entities 草稿（`source=ollama-draft`）。Ollama 只负责「找」，替换仍由 CLI 确定性执行；设备可选本机 Ollama 识别或在线 Agent 识别。默认模型 `qwen3.5:latest`，支持 .docx / 文字层 .pdf / .txt / .md，纯 stdlib HTTP 调用。
- 识别带原文逐字校验（容忍模型在字符间插空格），结构性字段（证件/手机/邮箱等）仍交给确定性扫描，不让模型报。
- SKILL.md 新增「实体识别：在线 Agent 还是本机 Ollama」工作流；环境自检补 `ollama list`。

## 0.10.3 - 2026-10-01

仅 Skill 文档与模板增强；Python 包不变（仍为 0.10.2）。

- Skill 新增「指哪打哪」选择性脱敏决策表：`--keep-categories` 反向枚举、点名人名 entities、`--preserve`、整方 `--redact-party` 的选用对照。
- Skill 新增提速工作流：OCR 只跑一次后在 markdown 上迭代；`--dpi 200`；批量 `--unify`；`verify` 退出码机器化验收。
- Skill 新增环境自检（CLI 在 PATH、Tesseract chi_sim）。
- 新增 `references/redaction-standards.md`：法释〔2016〕19号、个人信息保护法、GB/T 37964-2019、上海律协 AI 指引（2026）与工具参数对照；收录工具识别盲区（出生日期、车牌号、不动产权证号、无锚点姓名）。
- 新增 `references/entities.court-style.template.json`：裁判文书上网式隐名模板（保留姓氏+某、住所地到县/区、金额模糊化）。
- 交付清单新增「反推三问」验收项。

## 0.10.2 - 2026-09-28

- Release 增加 `legal-document-redactor-skillhub.zip`。压缩包根目录就是 `SKILL.md`，可直接上传 Skillhub。不要上传整仓 zip，也不要上传 `.skill`。

## 0.10.1 - 2026-09-28

- Skill 入口改成先跑 `redact --auto-confident`。技能卡片和默认提示不再要求先通读全文。

## 0.10.0 - 2026-09-27

一次扫完发布：不必先让模型手写实体表。

- `redact --auto-confident`：一次扫完高置信姓名、单位、地址、作品名和精确金额，不必先让模型手写 `entities.json`。`production` 仍保留当事人，只自动去掉第三人。
- 结构性识别补上带空格或短横线的手机号、身份证号，以及「账号 / 收款账户」引导的账号。纯数字串不再误判为统一社会信用代码。
- 简称（以下简称「…」）与全称共用同一个替身。
- 文档：移除中英文 README 中过期的 `v0.8` 限制标题，并补齐整方脱敏的 `party-spec`、整枚公章和未选方保留边界。

## 0.9.0 - 2026-09-01

整方脱敏发布：按用户选择遮挡甲方、乙方或双方，并完整覆盖名称、签名及公章。

- 默认 README、社区文件、CLI `--help` 与 Skill 入口改为简体中文优先；英文旁路为 `README.en.md`。
- 扫描件新增整方脱敏：用户可选择只遮甲方、只遮乙方或双方；用已确认标识遮挡名称、联系方式和账号，并用人工复核区域覆盖签名及整枚公章。未选方默认完整保留。
- `redact-scan` 新增 `--redact-party`、`--party-spec` 和可选的 `--also-redact-structural-all`，附虚构模板、Skill 路由说明及回归测试。

## 0.8.0 - 2026-08-29

可用性发布：Windows CLI、可读的 PDF 占位符、面向中文用户的落地页。

- Windows/cp1252：进程启动时把 stdout/stderr 重配为 UTF-8（`errors=replace`），`redact` 成功后打印中文疑似提示不再以退出码 1 结束。
- PDF `redact` 用 PyMuPDF `china-s` 绘制中文替身（`某甲`、`[手机号]`），不再出现 Helvetica `???`。
- CLI 导入 `pymupdf`（不再用已弃用的 `fitz`）；PyMuPDF 1.28+ 上 `--version` 干净。
- 双语 README：60 秒演示、虚构 `ai` / `production` 前后对照、双模式预览图。
- GitHub About 中文优先。Issue 模板禁止粘贴真实卷宗。
- GitHub Release 除 `.skill` 外附带 wheel 与 sdist。
- Pytest 对虚构合同走真实 CLI 双模式，含 cp1252 stdio。

## 0.7.0 - 2026-08-22

Batch two-pass workflow and directory operators.

- `legal-redactor redact DIR --unify` unifies entities first, then redacts every file with `entities.consistent.json`.
- `scan` and `verify` accept directories (optional `--recursive`, `--json`).
- Suspect heuristics add label-anchored **addresses** (`住所地`/`住址`/`地址`…).
- Tests cover unify-first batch stability, directory verify/scan, and address suspects.

## 0.6.0 - 2026-08-22

Cross-file consistency for multi-document matters.

- Added `legal-redactor unify DIR -o OUTDIR` to build `entities.consistent.json` with stable aliases across a folder.
- Detects replacement conflicts (same original → different replacements) from source scans or `*.ledger.json`.
- Batch `redact DIR` now writes `entities.consistent.json`, `consistency.report.json`, and `consistency.report.md`.
- Production mode unified rows may omit replacements for party person/org/address (intentional keep).

## 0.5.0 - 2026-08-21

Reviewability release: surface likely natural-language entities without guessing replacements.

- Added heuristic **suspect** detection (role-anchored persons, org suffixes, 《work titles》).
- `scan` prints suspect hints; `redact` writes `*.suspects.json` + summary section.
- `draft-entities` includes suspect rows (`source=suspect-hint`) by default; `--no-suspects` to disable.
- Suspects are **never auto-redacted** — agent/human must confirm role and optional replacement.
- False positives/negatives expected; blocklists cover common court labels and short bank labels.

## 0.4.0 - 2026-08-21

Usability release for real multi-file workflows. Redaction modes and structural
detectors are unchanged.

- Batch `legal-redactor redact DIR -o OUTDIR --mode …` over supported files (optional `--recursive`).
- New `legal-redactor draft-entities` subcommand (scripts/draft_entities.py is now a thin wrapper).
- DOCX: prefer per-run replacements so single-run bold/italic survives; cross-run entities still fall back to paragraph collapse.
- Regression tests for batch redaction, draft-entities, and mixed-run DOCX formatting.

## 0.3.1 - 2026-08-21

Patch release: ships the post-0.3.0 distribution and CI hardening already intended for users.
No change to redaction modes, structural detectors, or OCR behavior.

- Expanded CI to Python 3.10–3.12 on Ubuntu, Windows, and macOS.
- Added a reproducible `.skill` packer (`scripts/pack_skill.py`), `SHA256SUMS.txt`, and tag-triggered GitHub Releases.
- Aligned software versions across `pyproject.toml`, package `__version__`, and `.codex-plugin/plugin.json`.
- Generalized public-tree safety scan beyond filename denylist (emails, mobiles, IDs, case numbers, home paths).
- Corrected skill package limits text for v0.3 OCR / `redact-scan` support.
- Documented release steps in CONTRIBUTING.

## 0.3.0 - 2026-08-20

- Added `legal-redactor ocr` for local Tesseract OCR of scanned PDFs → `ocr.md` + CJK-normalized markdown.
- Added `legal-redactor redact-scan` for production court path: black-box structural PII on image-only PDFs via OCR word boxes.
- Documented scanned-PDF workflow under the skill package (`references/scanned-pdf.md`).
- Clearer error when `redact` is pointed at a textless PDF (points to `ocr` / `redact-scan`).

## 0.2.0 - 2026-08-20

- Added `--keep-categories` / `--extra-categories` on `redact`, `scan`, and `verify` so production filings can keep USCC (or other structural types) without failing residual scan.
- Added fictional full-risk 委托维权服务协议 sample + entities (`examples/fictional/sample_weiquan_text.py`).
- Added entities template under the skill package and `scripts/draft_entities.py` for structural drafts.
- Fixed DOCX handling for Word track-changes (`w:ins` / `w:del`) and run-split strings by flattening revisions and replacing at paragraph level in OOXML.
- Added fictional track-changes regression fixture.
- Declared `lxml` as a direct dependency.

## 0.1.0 - 2026-08-20

- Initial public preview of `legal-redactor`.
- Dual modes: `ai` (aggressive) and `production` (selective for court/opponent).
- Same-format outputs for DOCX, text-layer PDF, and text/markdown.
- Structural detectors: PRC ID, mobile/landline, email, bank account, case number, USCC.
- Agent/manual `entities.json` with stable aliases and role-aware production keeps.
- Residual structural scan, local ledger/summary artifacts.
- Claude/Codex skill package under `skills/legal-document-redactor`.
- Fictional fixtures, pytest suite, and `scripts/run_demo.py`.
