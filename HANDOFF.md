# HANDOFF — 文献知识图谱 Skill（Bohrium 产品赛第 10 题）

最后更新：2026-11-29（监测结束；最佳有效成绩 77 分）
仓库：`D:\projects\lkg-repo`；GitHub `Spaceburial/literature-knowledge-graph-skill`。77 分原始源码提交为 `30b6dd4`，当前工作副本已回退到该 `SKILL.md` 内容。

## 0. 一句话现状

**当前最佳有效结果是 attempt 124814：77 分，2026-11-29 07:38:49 UTC final。**
该包为 v1.5.2：18 行低开销 `SKILL.md`、全部脚本/资源和一行有效 `GITHUB_URL.txt`。
后续 v1.5.3 只增加一次绝对路径 `prepare_case.py` 调用，attempt 124923 得 70 分，未带来增益；
因此源码已回退到 77 分版本并冻结，不再新增提交。所有 attempt 均有终态，未发论坛帖。

| attempt | 时间 (UTC) | 包 | 结果 | 说明 |
|---|---|---|---|---|
| 122188 | 11-28 12:42 | v1.3.7 | 预检失败 | `outputs/graph.mmd` 不支持 |
| 122318 | 11-28 13:33 | v1.3.8 | 预检失败 | `outputs/graph.png` 不支持 |
| 123182 | 11-29 00:26 | v1.3.9 | 预检失败 | `outputs/ 缺少顶层 SKILL.md` |
| 123184 | 11-29 00:29 | v1.3.10 | **评测失败** | 进 Harbor 后 `RuntimeError`；包内文件当时全是 CRLF |
| 123234 | 11-29 01:07 | v1.3.11 | **评测失败** | LF；`RuntimeError`；当前日志 sha `8d72bf81…` |
| 123256 | 11-29 01:33 | v1.3.11 | **评测失败** | 同一 sha `8d72bf81…`、`files=44`；不是有效内容对照 |
| 123526 | 11-29 03:28 | v1.4.0 | **评测失败** | 03:51:10 结束；job 96932；ingress `67da5d9b…`；无分数 |
| 123732 | 11-29 03:54 | v1.4.0 direct | **评测失败** | 04:14:12 结束；harness=`scimaster`；同一 ingress；无分数 |
| 123950 | 11-29 04:17 | 单文件诊断 | **49.6667 分** | 04:42:15 final；证明提交路线可评分 |
| 124190 | 11-29 04:45 | 仅改 GitHub 文件 | **评测失败** | 05:06:04 结束；ingress 未变，不是有效内容对照 |
| 124253 | 11-29 05:07 | 诊断 SKILL + 全资源 | **66 分** | 05:31:04 final |
| 124396 | 11-29 05:34 | v1.5.0 完整流程 | **评测失败** | 06:00:43 结束；ingress `36a30772…`；无分数 |
| 124575 | 11-29 06:17 | v1.5.1 无强制脚本链 | **JudgeUnavailable** | 06:40:11 结束；暂时性 Judge 故障 |
| 124695 | 11-29 06:41 | v1.5.1 原包重试 | **61 分** | 07:10:02 final |
| 124814 | 11-29 07:13 | v1.5.2 低开销 + GitHub | **77 分** | 07:38:49 final；**最佳**；源码 `30b6dd4` |
| 124923 | 11-29 07:41 | v1.5.3 单步 normalizer | **70 分** | 08:02:09 final；未超过 77，已回退 |
| 125182 | 11-29 08:32 | v1.6.0 仅新增 usage 参考 | **60.3333 分** | 08:53:52 final；主 SKILL 未变；参考文件随后移出运行包 |

早期账本（113475/113476/114091…114113）见 `literature-knowledge-graph/docs/ATTEMPTS.md`。

## 1. 平台预检口径（已实测，不要再猜）

- 答案目录要交的是 **Skill 本体**：顶层必须有 `SKILL.md`（题面原文 "Put the Skill under
  /app/submission/SKILL.md"）。交运行结果（result.json 那一套）会被判"缺少顶层 SKILL.md"。
- 允许的扩展名：`md / json / csv / txt / py / sh`。实测被拒：`.mmd`、`.graphml`、`.png`；
  别人失败记录里点名的：`.jsonl`、`.tsv`、`.log`、`.ps1`。`.svg` 无样本。
- 预检只扫 `outputs/` 与其镜像 `results/`，**一次只报一个类型**，所以每多一种违规类型就多浪费一轮。
- `GITHUB_URL.txt` 必须放提交目录根，第一行写仓库链接（平台会单独取走，ingress 报 `files: 44`
  就是 45 个文件里减掉它）。
- 预检失败不扣提交次数；每道题最多 10 次，**只有被评分的那次才计数**。
- 上述扩展名限制针对**提交的 Skill 资源**。官方合同明确允许 case 运行时 `/app/output`
  保留二进制产物；若交付可编辑图，应同时生成真实 PNG/PDF 预览。

## 2. 未解问题：Harbor standalone `RuntimeError`

失败日志均在 ingress 成功后只给出：

```
[Harbor Verifier Failure]
STANDALONE_INGRESS {"kind": "standalone_submission_ingress", ... "canonical_path": "/app/submission",
  "copied": true, "submission_sha256": "...", "files": 16}
Standalone evaluation failed: RuntimeError
[harbor] verifier return_code=1
[harbor] verifier timed_out=False
```

新的受控结果：

- 单文件诊断 123950 得 49.6667；诊断说明加全部运行资源的 124253 得 66。
  因而平台、账户、trace、`scimaster` 路线以及“资源文件仅仅存在”都不是充分故障原因。
- 完整流程 123526 / 123732 / 124190 / 124396 均失败。v1.5.0 已缩短说明但仍失败，
  所以不能再把“SKILL 太长”当作已证实根因。
- 124190 只改了被剥离的 `GITHUB_URL.txt`，ingress 哈希未变，不能作为内容对照。
- 公开日志没有 case 级 traceback；具体触发点、包侧/执行器侧责任仍未确定。后续若继续，
  首先需要官方案例执行日志，或另行设计单一指令对照，不能再宣称已定位。

后续受控提交补充：无强制脚本链的 v1.5.1 在 Judge 恢复后得 61；低开销 v1.5.2 得 **77**；
仅增加一次 normalizer 的 v1.5.3 得 70。最佳版本已经能够稳定进入评分，本轮不再以旧 RuntimeError
为由继续修改 77 分流程。

## 3. 包的状态

### 最佳已评分包（77 分）

- 路径：`bohrium/submit_skill_v1.5.2`；17 文件 / 213,991 字节；包含一行有效 GitHub 链接。
- attempt **124814**，job 97862，2026-11-29 07:38:49 UTC final，score=77；bundle sha
  `e25b187317a35f377cf8ce1bfef721b8c5ccc24b967fd98d93adfdd9ad63d62b`。
- 对应源码 `30b6dd4`；zip：`bohrium/literature-knowledge-graph-skill-v1.5.2.zip`。

### 当前源码状态

- `literature-knowledge-graph/SKILL.md` 已恢复为上述 77 分内容，无强制 helper/script 调用。
- 自检 **34/34**、R18/R19 **12/12**；17 个资源文件仍完整保留。
- v1.5.3 单步 normalizer 得 70，不作为当前版本；其记录保留用于防止重复试验。
- v1.6.0 参考文档包得 60.3333；`references/usage.md` 仅保留在 GitHub，v1.6.1 构建器已恢复为
  17 文件，且内部文件内容/权限与 77 分包完全一致。

## 4. 路径与命令

```
D:\projects\lkg-repo                         仓库（最终 main 哈希以 git ls-remote 为准）
  literature-knowledge-graph\                Skill 源 + 开发测试/demo/docs；当前为 77 分内容
  build_submission.py                       运行包 allowlist + UTF-8/LF/大小/frontmatter 检查
  build_zip.py                              zip 显式写 0755/0644
  bohrium\submit_skill_v1.5.2\              最佳 77 分 outputs（17 文件）
  bohrium\literature-knowledge-graph-skill-v1.5.2.zip
  bohrium\trace_v1.5.2.raw_messages.jsonl   77 分提交所用脱敏 conversation-record
  bohrium\playground-arm-v1.5.2-direct.zip  124814 实际上传 bundle
  bohrium\monitoring_summary.json           最终结果汇总
  bohrium\submit_skill\                     旧 v1.3.11，勿用于新提交
  challenge\                                官方题面
D:\projects\clitest\node_modules\.bin\playground   CLI 0.1.58
```

本机 PowerShell 测试（实际 Python 路径用于避开 WindowsApps 别名）：

```powershell
$env:PYTHONUTF8 = "1"
$env:PATH = "C:\Users\16932\AppData\Local\com.bohrium.runtime\windows-x86_64\python-06bbd34087073da8\dependencies\python;D:\tools\pyshim;C:\Program Files\Git\bin;" + $env:PATH
cd D:\projects\lkg-repo\literature-knowledge-graph
python tests/selftest.py
python tests/regression/regression.py
```

构建（builder 拒绝覆盖非空目录；后续修改请使用新版本目录）：

```bash
cd /d/projects/lkg-repo
python build_submission.py literature-knowledge-graph bohrium/submit_skill_v1.5.4
python build_zip.py bohrium/submit_skill_v1.5.4 bohrium/literature-knowledge-graph-skill-v1.5.4.zip
```

当前不再提交。若以后获得新的优化依据，`--outputs` 必须指向当时重新构建并验证的新包；
`--trace` 使用对应工作的真实会话轨迹，不要拿旧 `bohrium/trace.jsonl` 冒充本版工作记录。
用户本轮授权自主修改与提交；未授权事项仍按普通权限边界处理，本轮未发讨论区帖子。

## 5. 本机环境坑（都是踩过的）

- Windows 的 `python3` 是 AppInstaller 转发器，非交互下退出 49 且无输出。仅把
  `D:\tools\pyshim` 放前面仍不够：垫片里的 `exec python` 也可能命中失效的 WindowsApps
  `python`。本次已验证的办法是把实际 Bohrium Python 的 `dependencies\python` 目录同时放到
  PATH 最前，并设置 `PYTHONUTF8=1`；命令见 §4。
- 给原生命令（python / node / curl）传路径必须写 `D:/…` 或相对路径；`/d/...` 会被解释成 `D:\d\...`。
  `run.sh` 自己做了 `pwd -W`，直接 `bash run.sh` 没问题。
- 仓库原先 `core.autocrlf=true`，导致打包出去的全是 CRLF（Linux 上 `bash run.sh` 与 frontmatter
  解析都会挂）。现在仓库级 `core.autocrlf=false` + `.gitattributes`，自检第 34 条会拦。
- GitHub 推送没有 TTY 会失败，用 GCM 显式指定：
  `git -c credential.helper= -c credential.helper="C:/Users/16932/AppData/Local/hermes/tools/git-2.53.0+3-win32-x64/mingw64/bin/git-credential-manager.exe" push origin HEAD:main`
- `api.github.com` 通、`github.com:443` 时不时被重置，推送失败就重试一两次。

## 6. 凭据

- `PLAYGROUND_TOKEN`：用户提供的 `asp_…`（只在环境变量里用，不落盘）。
- CLI 认证状态：`playground auth status`（当前身份 `spaceburial` / user 4759943）。
- GitHub：Windows 凭据管理器里有 GCM 令牌，见 §5 的推送命令。

## 7. 下一步（按顺序）

1. **停止继续提交。** 所有当前 attempt 已有终态；最佳有效成绩为 124814 的 **77 分**。
2. 当前 `SKILL.md` 已回退到该 77 分内容；后续 124923 的 70 分单步 normalizer 不作为当前版本。
3. 保留 `bohrium/monitoring_summary.json`、`docs/ATTEMPTS.md` 和本文件作为最终证据；失败项保持
   score=null，不能写成 0 分或正常评分。
4. 本轮没有发布论坛内容。若未来重开优化，应先有新的评分维度或 case 级证据，避免重复已试变体。

## 8. 复评帖草稿（**暂缓，用户明确要求先不发帖**）

> 注意：以下为旧稿，不可直接发布。当前 API 对 123234 / 123256 均返回
> `8d72bf81c54069fd06715ebd6a638907e16579c23b8478917d3db1b29164c6e5`；二者不是不同内容的
> 对照。若以后需要复评，应基于新 attempt 和当时日志重新起草。

> **标题**：[请求复评] product-arena-10-760d1a0b attempt #123234 / #123256：Harbor verifier RuntimeError
>
> 两笔提交都通过格式预检并成功 ingress（`canonical_path=/app/submission`, `copied=true`,
> `submission_sha256` 当前均为 `8d72bf81…`, `files=44`），随后在 verifier 内报
> `Standalone evaluation failed: RuntimeError`，`verifier return_code=1`, `timed_out=False`。
> 两笔包的形态相同：`outputs/SKILL.md` + 完整 Skill 树（md/json/csv/py/sh/txt，45 文件，LF 行尾，
> `run.sh` 0755），本地自检 34/34（Linux CI 通过）、回归 102/102。
> 同 challenge 的其他提交可以正常出分（如 #123172 72 分），所以这不是"评分门槛"问题。
> 请求：(1) 重跑 #123234 / #123256；(2) 说明 standalone 评测要求的入口与目录约定，
> 以便我们自检。若需要，我可以提供 bundle、trace 与 sha256。
