# Skill 竞赛提交手册

## 1. 适用范围

本手册用于 Bohrium 产品赛中的“制作并提交 Agent Skill”类任务，沉淀文献知识图谱题的实际提交经验。
其中标注为“本题”的目录、数量上限、CLI 参数和评测状态，必须在其他题目中重新核对；不得把本题的
运行路径或评分规则当作所有题目的固定接口。

核心原则是：**提交可加载、可运行的 Skill，而不是提前写好的正式答案。** 平台负责组织案例、基础
Agent 对照、白板和评分；参赛者提供方法、流程、必要脚本与可复用资源。

## 2. 开始新题时的顺序

1. 完整阅读题面、评分表和 Runtime contract，摘录输入路径、输出字段、资源限制、运行预算和交付物。
2. 明确 Skill 的触发场景与附近的不触发场景，避免把普通问答、摘要或一次性项目强行做成 Skill。
3. 建立可见工作副本，保留源码、测试和开发示例；正式包只选择运行所需文件。
4. 先写最小可用 `SKILL.md`，再补确定性脚本、schema、模板和必要参考文档。
5. 用一个真实或明确标注的合成小案例验证正向流程，并验证至少一个失败场景。
6. 构建正式包，检查格式、路径、依赖、权限、大小、GitHub 链接和敏感信息。
7. 提交后持续查询到正式终态，记录 attempt、job、bundle、ingress、源码 commit 和真实分数。
8. 一次只改一个主要变量；保留最佳版本及回退点，不用无依据的整包重写追逐分数。

## 3. 正式提交目录

本题要求 `--outputs` 指向 Skill 本体目录，顶层直接存在 `SKILL.md`。典型结构为：

```text
submission/
  SKILL.md
  GITHUB_URL.txt
  run.sh                  # 可选：存在 Shell 入口时
  scripts/                # 确定性或可复用处理脚本
  schema/                 # 可选：结构约束
  templates/              # 可选：输入/标注模板
  references/             # 可选：确有必要的分支说明
```

`SKILL.md` 至少应写清用途、触发条件、调用方式、输入、输出、主要步骤、异常处理和自查方法。
题面要求最小示例时，示例必须标明“示例/合成”，不能冒充正式案例结果。

建议保持 YAML frontmatter 仅含 `name` 与 `description`：

```yaml
---
name: example-skill-name
description: 说明何时使用、处理什么输入、产生什么结果，以及明确的触发边界。
---
```

目录名使用小写 kebab-case，并保持在 64 字符以内。脚本接受显式输入和输出，失败返回非零状态；
从 Skill 安装目录解析资源，不依赖当前工作目录、作者私人路径或未声明的软件。

### 不应进入正式包的内容

- 官方案例答案、白板、预先生成的 `result.json` 或其他正式测试输出；
- 开发测试、缓存、`__pycache__`、`.pyc`、本地日志、构建回执和提交账本；
- 与运行无关的开发说明、重复文档、样例答案和 benchmark 输出；
- 令牌、Cookie、认证头、私有路径或包含敏感信息的原始会话；
- 软链接，以及题面未允许的二进制或导出文件。

开发示例和测试可以留在公开源码仓库，但应与正式运行包分开。若示例可能被误认为正式答案，就不要
放入提交目录。

## 4. 本题实测的资源限制与文件类型

本题公开约束为：最多 **50 个 UTF-8 文本文件**，单文件不超过 **500 KB**，总计不超过 **2 MB**，
不允许软链接。其他题目必须重新检查这些上限。

本题实测与提交经验表明，正式 Skill 包应优先只使用：

```text
.md  .json  .csv  .txt  .py  .sh
```

本题曾明确拒绝 `.mmd`、`.graphml` 和提交目录中的 `.png`；其他记录还出现 `.jsonl`、`.tsv`、`.log`
和 `.ps1` 被拒绝的情况。`.svg` 在本题没有可靠通过样本。不要为了保留开发导出格式而冒险，正式包
默认只带题面明确允许且运行需要的类型。

必须区分两个层面：

- **Skill 提交资源**：受上述文本与后缀限制，位于提交目录；
- **案例运行时产物**：由 Agent 在正式案例中新生成。若题面允许，`/app/output` 可保留 PNG/PDF 等
  二进制文件。可编辑 Office、幻灯片或图形产物应按题面提供真实 PDF/PNG 预览。

不要把“提交包不能带 PNG”误写成“案例运行也不能生成 PNG”。

## 5. 官方运行时合同：本题模板

本题评测器将参赛 Skill 安装到 `/skills/weekly-skill`，在每个固定原始案例上运行官方 Harness。
主要输入与输出为：

```text
/input/task.md
/input/case.json
/input/environment/resources.yaml    # 若案例提供
/app/work/                          # 中间文件
/app/output/result.json             # 最终结构化结果
```

处理时遵守以下规则：

1. 完整读取 `task.md` 与 `case.json`，保留原始 `case_id` 和每个 `output_contract` 字段。
2. `resources.yaml` 中的 bundled 文件路径相对于其所在 `environment/` 目录解析。
3. 区分科学材料、接口文档、执行文档和工具资源，不要把所有 JSON 都当成论文。
4. 阅读实际材料，不根据文件标签、领域常识或示例推断答案。
5. `result.json` 除原始合同字段外，还应按题面保留运行状态、来源、不确定性和变更记录。
6. 部分完成必须说明限制；材料缺失、无法判断和运行失败分别记录。
7. 不查找、不重建、不提交组织方白板或无 Skill 基线答案。

本题固定运行三个案例，并比较不加载 Skill 与加载参赛 Skill 的实际结果；双方使用相同案例、任务和
可比条件。参赛者无须另交三个案例、白板或预先生成的正式答案。

## 6. GitHub 公开链接规则

在提交目录根路径放置 `GITHUB_URL.txt`，第一行写公开仓库、目录或文件的 HTTPS 链接：

```text
https://github.com/<owner>/<repository>/tree/main/<task-directory>
```

若一个仓库包含多个作品，链接应直接指向本题目录或文件。顶层已有 `SKILL.md` 时通常不需要第二行。
如确需第二行指定作品文件，它必须是**本次提交目录内真实存在的相对文件路径**，例如 `SKILL.md`；
不能填写只存在于源码仓库、但不存在于提交包中的目录名。

提交前必须：

- 用未登录浏览器或公开 API 确认仓库与目标路径可访问；
- 确保公开说明、源码和实际提交版本一致；
- 在本地记录 commit，并在推送后独立核对远端分支哈希；
- 不把 GitHub 或 Playground 令牌写入文件、trace、zip、commit 或日志。

注意：本题 `GITHUB_URL.txt` 会在 standalone ingress 前被单独取走。只修改该文件可能不会改变自己
看到的 `submission_sha256`，因此它不是 Skill 内容修复的有效对照。

## 7. Windows 构建与验证

### 行尾和权限

- 所有代码与 Markdown 使用 UTF-8、LF；避免 Windows 自动转换为 CRLF。
- Shell 入口在目标 Linux 包中应为 `0755`，其他文件为 `0644`。
- 在 Windows 上用真实 `bash -n` 检查 Shell 语法，不要把 NTFS 缺少 Unix 执行位误报为脚本错误。
- 从与 Skill 无关的工作目录调用一次，确认没有依赖当前目录。
- 运行中文或 UTF-8 JSON 测试时设置 `PYTHONUTF8=1`，避免按系统 GBK 读取。

### 构建器

正式包应由明确的 allowlist 构建，而不是直接压缩整个开发仓库。本题的 `build_submission.py` 是示例，
其中固定文件和脚本清单针对文献知识图谱；用于新题时必须重新审查，不能原样照搬。

归档比较应同时检查：

- 文件相对路径集合；
- 每个文件的内容哈希；
- Shell 与其他文件的 Unix 权限；
- 总文件数和总大小。

zip 整体 SHA-256 可能因根目录名称或归档元数据不同而不同。若需要判断内容是否一致，应剥离版本化
根目录后逐项比较，不要仅凭两个 zip 哈希不同就认定 Skill 内容发生变化。

### 最小验证集合

1. frontmatter、目录名和引用资源检查；
2. 一个代表性正向任务；
3. 一个材料缺失或不可读任务；
4. 一个应返回“不确定”而非编造答案的任务；
5. 一个附近的不触发请求；
6. 脚本正常退出与失败非零退出；
7. 输出合同字段、状态、来源与不确定性检查；
8. 正式包中无答案、无密钥、无缓存、无软链接、无禁用后缀。

## 8. Playground CLI 提交流程

本题使用的直接提交形式为：

```powershell
playground trace validate --trace <TRACE_JSONL>
playground submit `
  --challenge-id <CHALLENGE_ID> `
  --outputs <SKILL_DIRECTORY> `
  --trace <TRACE_JSONL> `
  --model unknown `
  --harness scimaster `
  --no-auto-skills `
  --bundle-out <BUNDLE_ZIP>
playground status --attempt-id <ATTEMPT_ID> --json
```

其他题目应使用实际 challenge id、Harness 和模型信息。不知道模型时保留 `unknown`，不要编造模型名。
`--outputs` 是包含顶层 `SKILL.md` 的目录，不是单独文件，也不是案例结果目录。

本题曾遇到预构建 bundle 缺少 `native_trace/` 的问题；将同一份 JSONL 改由 `--trace` 入口传入后，
CLI 生成了恰好一个 native trace。不要复用旧题的 `trace.jsonl` 冒充新题工作记录。优先使用真实原生
会话记录；若只能提供脱敏的可见上下文导出，应明确其不是完整 native session log。

提交前检查 trace 和 bundle 中不存在令牌、认证头或其他敏感字符串。提交后保存：

```text
challenge_id
attempt_id
job_id
源码 commit
Skill 目录与 zip
bundle SHA-256
native trace SHA-256
submission/ingress SHA-256
创建时间与终态时间
最终分数或真实错误分类
```

## 9. 状态轮询与终态判断

建议每约 30 秒查询一次，并允许偶发网络错误。轮询 `fetch failed` 只是查询失败，不是平台评测失败；
本地监控进程超时也不代表平台任务被终止。

| 平台表现 | 解释与动作 |
|---|---|
| `queued` / `evaluating` | 继续等待，不宣称成功或失败 |
| `workerStatus=harbor_scored`，但仍非 `final` | 已有内部成绩，继续等最终入账 |
| `state=final`、`execStatus=completed`、`scoreIsFinal=true` | 记录正式分数 |
| `execLog` 报不支持的文件类型 | 预检失败，没有进入有效内容评分 |
| `Standalone evaluation failed: RuntimeError` | 执行错误，不是 0 分；需要日志或单变量诊断 |
| `Standalone evaluation failed: JudgeUnavailable` | Judge 暂不可用；可原包重试一次，连续出现则停止 |
| `score=0`，但 `displayScore=null`、结果含 `evaluation_error` | 不是实际 0 分，保持 score=null 记录 |
| 新旧提交的 ingress 哈希相同 | verifier 看到的内容可能没变，不构成内容对照 |

一次提交被 worker 接收不代表评分完成。`resultsJson.harbor_score` 已出现但状态仍非 `final` 时，也应
继续查询。只有平台正式终态才能进入成绩账本。

## 10. 失败修复与分数优化

1. **先分类**：格式预检、资源加载、案例执行、Judge 可用性和正常低分是不同问题。
2. **保留证据**：保存真实日志、哈希、版本和终态，不用记忆补写错误信息。
3. **单变量对照**：说明、脚本调用、参考文件、GitHub 链接和 trace 分开测试。
4. **暂时故障原包重试**：例如单次 `JudgeUnavailable` 可不改包重试；不要借重试偷换内容。
5. **执行错误不盲改科学规则**：没有 case 级 traceback 时，不能断言责任在平台或包侧。
6. **最佳版本可回退**：记录最佳 attempt 对应 commit，并验证回退后的文件内容一致。
7. **无维度明细时不作定量归因**：总分变化可能包含运行波动，不能声称某项规则具体贡献了多少分。
8. **达到稳定高分后减少赌博式修改**：没有新评分证据时，优先冻结实际流程，只修明确的合同问题。

本题最终经验是：较短主指令、完整必要资源和有效 GitHub 链接取得了最佳 77 分；强制完整脚本链曾
出现 `RuntimeError`，额外单步 normalizer 和额外参考文件包均未超过最佳版本。这是本题观测，不是其他
题目的通用分数公式。

## 11. 提交账本模板

| 时间（UTC） | Attempt | Job | 版本/Commit | Bundle SHA | Ingress SHA | 终态 | 分数 | 结论 |
|---|---|---|---|---|---|---|---|---|
| 实际时间 | 实际编号 | 实际编号 | 实际版本 | 实际哈希 | 实际哈希 | queued/final/failed 等 | 数字或 null | 下一步依据 |

失败但没有正常评分时写 `null`，不要写成 `0`。平台只给总分时，不虚构评分维度或每个案例的分数。

## 12. 新题提交前检查单

- [ ] 已重新阅读新题题面、评分表和 Runtime contract。
- [ ] `SKILL.md` 位于提交目录顶层，frontmatter 和触发边界有效。
- [ ] 输入、输出、调用、依赖、异常和最小示例符合新题要求。
- [ ] 没有正式答案、白板、开发输出、缓存、软链接或敏感信息。
- [ ] 文件数量、大小、后缀、UTF-8/LF 和 Shell 权限通过检查。
- [ ] 正向、失败、不确定和不触发场景均已验证。
- [ ] GitHub 链接未登录可访问，指向本题作品，版本与提交一致。
- [ ] trace 属于本次工作且通过 CLI 校验，模型和 Harness 未伪造。
- [ ] 已记录 attempt、job、commit、bundle 和 ingress 哈希。
- [ ] 已等待到正式终态，并按真实分数或错误类型更新账本。
- [ ] 最佳版本及其回退点已保留。
