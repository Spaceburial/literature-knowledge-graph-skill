# Attempt ledger

Every submission we made, the state the platform reports for it, and what was learned. Each row
is a `GET https://play.bohrium.com/api/attempts/{id}` reading taken 2026-11-28 (UTC+8); failed
attempts stay in the table.

| when (UTC) | attempt | status | exec | score | queue | note |
|---|---|---|---|---|---|---|
| 2026-11-26 13:06 | 113463 | draft | - | 0.0 | incomplete bundle | 平台 ARM 上传实验:`bundleStatus=incomplete`,报缺 execution / characterization / trace 三模态;`POST /submit` 400 要求轨迹。结论:本题不走该通道 |
| 2026-11-26 13:10 | 113475 | pending_review | failed | 0.0 | 重复提交 | 平台按 `outputs/` 文件的 SHA256 判重,内容与 113476 相同 → 只评最新一笔,本笔不评("不扣除提交额度") |
| 2026-11-26 13:10 | 113476 | pending_review | failed | 0.0 | 预检 | `outputs/graph.mmd`、`results/graph.mmd` 不支持的文件类型;v1.0 包,`sha256 c1bb5398…` |
| 2026-11-27 00:58 | 114091 | pending_review | failed | 0.0 | 预检 | `outputs/graph.graphml`;v1.3.2,`sha256 464a9451…` |
| 2026-11-27 00:58 | 114092 | pending_review | failed | 0.0 | 预检 | 与 114091 同包,相隔 8 s |
| 2026-11-27 01:05 | 114103 | pending_review | failed | 0.0 | 预检 | `graph.graphml`;v1.3.3,`sha256 73fde0cf…` |
| 2026-11-27 01:14 | 114109 | pending_review | failed | 0.0 | 预检 | `graph.graphml`;v1.3.5,`sha256 f9d53d84…` |
| 2026-11-27 01:21 | 114113 | pending_review | failed | 0.0 | 预检 | `graph.graphml`;v1.3.6,`sha256 a86fec8f…`。该包同时带 `graph.mmd`,预检只点名一个类型 |
| 2026-11-28 12:42 | 122188 | pending_review | failed | 0.0 | 预检 | v1.3.7(去 graphml,仍带 `graph.mmd` / `graph.svg`)→ **`outputs/graph.mmd` 不支持**,与预期一致 |
| 2026-11-28 13:33 | 122318 | pending_review | failed | 0.0 | 预检 | v1.3.8(47 文件,包内确无 mmd/graphml/svg),但答案目录带了 `graph.png` → **`outputs/graph.png` 不支持**。结论:PNG 也被拒 |
| 2026-11-29 00:26 | 123182 | pending_review | failed | 0.0 | 预检 | v1.3.9,类型全清后改报结构:**`outputs/ 缺少顶层 SKILL.md 文件`**。说明答案目录该放 Skill 本体,不是运行结果 |
| 2026-11-29 00:29 | 123184 | pending_review | failed | 0.0 | 评测 | 过了格式预检,进 Harbor standalone 评测后 **`RuntimeError`**;包内文件全是 CRLF。见 CHANGELOG 1.3.11 |
| 2026-11-29 01:07 | 123234 | pending_review | failed | 0.0 | 评测 | v1.3.11 LF 包仍 `RuntimeError`;当前 API ingress sha `8d72bf81…`,files=44 |
| 2026-11-29 01:33 | 123256 | pending_review | failed | 0.0 | 评测 | 02:00:31 更新,同一 `RuntimeError`;当前 API 与 123234 **sha 完全相同**,故不是有效的内容对照 |
| 2026-11-29 03:28 | 123526 | pending_review | failed | null | 评测 | 03:51:10 失败；v1.4.0，17 文件；修复 native trace 后 job 96932；bundle sha `26e150ff…`；standalone `RuntimeError`，ingress `67da5d9b…` |
| 2026-11-29 03:54 | 123732 | pending_review | failed | null | 评测 | 04:14:12 失败；直接 outputs+trace，harness=`scimaster`，job 97113；同一 ingress `67da5d9b…`，排除 harness 元数据解释 |
| 2026-11-29 04:17 | 123950 | scored | completed | **49.6667** | final | 04:42:15 出分；单文件最小诊断 Skill，job 97205；证明账户、平台与 trace 路线可评分 |
| 2026-11-29 04:45 | 124190 | pending_review | failed | null | 评测 | 05:06:04 失败；只改 `GITHUB_URL.txt`，该文件被剥离，ingress 仍为 `67da5d9b…`；不是 verifier 内容对照 |
| 2026-11-29 05:07 | 124253 | scored | completed | **66** | final | 05:31:04 出分；精简诊断 SKILL + 全部 15 个运行资源，job 97381 |
| 2026-11-29 05:34 | 124396 | pending_review | failed | null | 评测 | 06:00:43 失败；v1.5.0 精简正式 SKILL + 完整流程，job 97499；新 ingress `36a30772…`，仍 `RuntimeError` |
| 2026-11-29 06:17 | 124575 | pending_review | failed | null | 评测 | 06:40:11 `JudgeUnavailable`；v1.5.1 无强制脚本链，job 97655；ingress `f12ff835…` |
| 2026-11-29 06:41 | 124695 | scored | completed | **61** | final | 07:10:02 出分；v1.5.1 原包重试，job 97766；确认 Judge 暂时故障后可评分 |
| 2026-11-29 07:13 | 124814 | scored | completed | **77** | final | 07:38:49 出分；v1.5.2 低开销 18 行 SKILL + GitHub，job 97862；**最佳有效成绩**；源码 `30b6dd4` |
| 2026-11-29 07:41 | 124923 | scored | completed | **70** | final | 08:02:09 出分；v1.5.3 仅加一次绝对路径 prepare_case，job 97925；未超过 77，随后回退 |
| 2026-11-29 08:32 | 125182 | scored | completed | **60.3333** | final | 08:53:52 出分；v1.6.0 主 SKILL 与 77 分版同哈希，仅新增 usage 参考，job 98137；无增益，随后从运行包移除 |

## 预检口径 — 十笔失败全部卡在这里(2026-11-28/29 实测)

`GET /api/challenges/product-arena-10-760d1a0b` 的 `scoring` 字段:

```json
{"strategy": "human_review_only",
 "formula_summary": "No automated scoring; reviewers grade attempts manually.",
 "score_range": [0, 100]}
```

即评分由人工完成，但提交仍会经过 Harbor standalone 执行 worker。此前"worker 打分前沿冻结在 112648"的
推断不成立；早期失败多在格式预检，而 123184 / 123234 / 123256 已进入 standalone 执行后报
`RuntimeError`，两者必须区分。原文是

> 【未进入沙箱评测 · 格式不匹配（不扣次数）】提交格式不匹配（预检未通过）：
> `outputs/graph.mmd` 属于不支持的文件类型（unsupported Skill resource: graph.mmd）；
> `results/graph.mmd` 属于不支持的文件类型（unsupported Skill resource: graph.mmd）。

从八条 `execLog` 反推出来的三条规则:

- **扫的是 `outputs/`,不是 `skills/`。** 113476 包里 `skills/…/output/graph.graphml` 确实存在却
  没被点名,而 `outputs/` 与 `results/` 被同时点名——后者是前者的镜像。
- **一次只报一个类型。** 114113 同时带 `graph.graphml` 与 `graph.mmd`,只报了 graphml。包里每多
  一种被拒的类型,就多浪费一轮 1.5–3 h。
- **被拒就什么都看不到。** 预检失败不进沙箱,评审拿不到任何产物与轨迹,分数没有意义。

答案目录要交的是 **Skill 本体**：顶层必须有 `SKILL.md`，连同 `scripts/`、`docs/`、`schema/` 等
(`--outputs` 指到 Skill 目录本身)。文件类型限文本与代码:`md / json / csv / txt / py / sh`。
`.mmd`、`.graphml`、`.png` 实测被拒;`.jsonl`、`.tsv`、`.log`、`.ps1` 在别人的失败记录里被点名;
`.svg` 没有观测样本。提交包不应携带预制正式答案；官方案例运行时生成的 `/app/output` 是另一层，
可按题面保留 JSON/CSV/Markdown，并在交付可编辑图时生成真实 PNG/PDF 预览。开发示例与测试只留在源码仓库。
v1.3.8 + v1.3.9 把这条写进了代码与测试:

- `export_graph.py` 默认只写 `nodes.csv` / `edges.csv` / `evidence.csv` / `graph_report.md`;
  `--mmd` / `--graphml` 才写图格式。
- `run_all.py` 默认不跑 `render_svg.py`,也不跑 `render_png.py`;`--diagrams` 恢复 mmd + graphml + svg,
  `--png` 单独恢复 PNG 预览。
- `examples/demo_perovskite/output/` 不再带这三种文件。
- 自检 34 项(新增包内类型审计、运行输出目录类型审计);回归 **R1–R18 / 102 项**(R18 锁死默认
  产物集合与 SKILL.md 的产物行)。

## 配额与不可替换

- 预检失败不扣提交次数(平台原话"不扣除您的提交次数"),但每轮仍要等 1.5–3 h,并留下一行记录。
- 平台**不允许**替换既有 attempt 的包:`--attempt-id X --bundle …` 返回
  `HTTP 409 submission_conflict`("this attempt already has a different submission")。修正只能
  新开一笔;11-27 01:04 UTC 实测,不是推测。
- 113475/113476 是"同包重复提交"的实测样本:平台按产物 SHA256 判重,只评最新一笔,平台没有删除入口。

## Attribution rule — what a score means, fixed before the score arrives

平台只返回总分，没有各评分维度明细；不同版本的分差可能同时包含内容变化与服务波动，不能由单次
分差作确定因果归因。以下动作阈值是本项目的管理规则，不是官方内部分档。达到 77 后按表冻结抽取流程。

| observation | reading | action |
|---|---|---|
| `execStatus=failed` 且 `execLog` 提到"不支持的文件类型" | 预检没过,评分环节根本没看到包 | 只改文件类型,不动抽取规则,自检全绿再交一笔 |
| `execStatus=failed`,日志是崩溃/超时/路径问题 | 执行没过,分数与 Skill 质量无关 | 修执行路径,不改编排 |
| `execStatus` ok,分数 < 62 | Skill 被读过但没帮上忙,或帮了倒忙 | 按维度改最低的一项,不要整包重写 |
| `execStatus` ok,62 ≤ 分数 < 72 | 噪声带内,与 CLI 通道同行 50–65 的分不开 | 一次只改一处,包保持稳定以便比较 |
| `execStatus` ok,分数 ≥ 72 | 包本身是资产,继续改就是赌博 | 冻结抽取规则,只做文档/基建修复 |
| 任一维度 0 分(实际效果/使用增益/创新增益/可靠体验/生态贡献) | 该维度没有被识别到,通常是缺产物而不是质量差 | 补那一类产物,不要改别的 |

`modelTag` 一直是 `unknown`:CLI 的 `--model` / `--harness` 是自报字段,这个环境不提供真实标识
(没有 `PLAYGROUND_MODEL` / `PLAYGROUND_HARNESS`,也没有 `/logs/agent` 会话文件)。编一个名字等于
在评审面前造假,所以留 `unknown`。

## 包与验证的既有事实(不要退化)

- v1.4.0 结构：17 文件 / 233,311 字节 / 单文件 ≤ 52,942 字节 / 无软链（上限 50 文件、500 KB、2 MB）。
- v1.4.0 自检 34 项 + 回归 R1–R19 / 114 项；demo 产物 `status=success`、35 节点 / 34 边、覆盖 1.0、
  9 条合并决策、4 类冲突、6/6 查询。v1.5.0 仅改变说明与构建约束，自检 34/34、R18/R19 12/12，
  独立 demo 同样成功，但平台 attempt 124396 仍为 `evaluation_error`，没有分数。
- 样例语料两篇真实 OA:P1 `10.3390/polym18202535`,P2 `10.1038/s41467-026-77052-8`(CC BY-NC-ND 4.0)。
  位置一律 JATS 段落 id,不写 PDF 页码。
