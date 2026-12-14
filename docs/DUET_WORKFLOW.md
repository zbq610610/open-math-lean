# 在 Claude Duet 云端环境里怎么干活（2026-12-14 实测）

`PROTOCOL.md` 是规则；这份文件说明在这个云端环境里**具体怎么做到**这些规则。
环境的网络是有意限制的：**不要**通过镜像、代理、把缓存转存到 Release 等任何别的途径去拿被拦的东西。

## 1. 环境实测

| 能用 | 被拦（别再试） |
|---|---|
| `github.com`、`raw.githubusercontent.com`、`gh api`（REST） | `cache.mathlib.org`（Mathlib 编译缓存） |
| WebFetch / WebSearch 工具（见第 3 节） | `releases.lean-lang.org`、`reservoir.lean-lang.org` |
| 4 核、约 15 GB 内存 | 在 shell 里 curl：arxiv.org、api.crossref.org、api.openalex.org、zbmath.org、oeis.org、erdosproblems.com、zenodo.org |

结论：本地没有编译好的 Mathlib，所以**本地跑不了 `lake build` / `scripts/check.sh`**；
Lean 检查交给 GitHub Actions；文献查询用 WebFetch 工具，不用 shell 脚本。

## 2. 开工（约 1 分钟）

```bash
bash scripts/bootstrap.sh
```

装 Lean 工具链（从 GitHub），并把 Mathlib 及其依赖的**源码**拉到 `.lake/packages/`（约 20 秒）。
它会跳过 Mathlib 缓存（被拦），不会卡住。源码可以用来查引理名和写法：

```bash
grep -rn "theorem Finset.card_le_card" .lake/packages/mathlib/Mathlib | head
grep -rln "subset sum" .lake/packages/mathlib/Mathlib | head
```

不依赖 Mathlib 的纯 Lean 小文件可以本地直接检查：`lean Foo.lean`（`import Mathlib` 的不行）。

## 3. Lean 检查：推送 → 等 CI → 读报错

CI（`.github/workflows/lean.yml`）在**每个分支的每次推送**上运行 `scripts/check.sh`：
禁用构造检查（sorry/admit/axiom/native_decide 等）+ `lake build` + `OpenMath/Audit.lean` 公理审计。

```bash
git push origin <你的工作分支>          # 或 main
bash scripts/ci_wait.sh                 # 等 HEAD 这次提交的 CI；可传 <sha> [超时秒数]
```

- 退出码 0 = 通过（会打印公理审计结果）；1 = 失败（打印 `文件:行:列` 的报错和未解目标）；2 = 超时或 API 出错。
- 一次 CI 约 **2–2.5 分钟**（大部分是在 GitHub 那边下载 Mathlib 缓存；试过 Actions 缓存，反而更慢，已去掉）。所以每推一次之前先把能改的都改好，别一行一推。
- 实测（2026-12-14）：故意放一个 `sorry` 和一个错误定理，`ci_wait.sh` 准确报出了两处（`CiProbe.lean:5` 的 sorry，`CiProbe.lean:7:51 unsolved goals ⊢ False`）。

**分支用法：**
- 没写完、要反复试的 Lean 推到本会话的工作分支（会话说明里给的 `claude/...` 分支），在那里迭代到 CI 通过。
- CI 通过后再合进 `main`（`git checkout main && git merge --ff-only <分支>` 或 cherry-pick），推送，再跑一次 `ci_wait.sh` 确认 `main` 是绿的。
- `main` 必须始终通过 CI。推到 `main` 后如果 CI 红了，立刻修好或 `git revert`。
- 第 10 节收尾里的"确认 `lake build` 通过"＝"确认 `main` 最新提交的 CI 通过"。

## 4. 文献核查：用 WebFetch，不用脚本

在 shell 里用 curl/Python 请求 arXiv、Crossref、OpenAlex、zbMATH、OEIS 都会被拦，不要写这类脚本。改用 WebFetch 工具读下面这些地址
（2026-12-14 逐个实测可用）。把 `<...>` 换成检索词，空格写成 `+` 或 `%20`。

| 用途 | 地址模板 | 实测 |
|---|---|---|
| 按书目信息找 DOI | `https://api.crossref.org/works?query.bibliographic=<作者+标题词>&rows=5` | 可用；偶尔被 WebFetch 服务限流，隔一步再试一次 |
| 按 DOI 核对 | `https://api.crossref.org/works/<DOI>` | 同上 |
| 找最新进展（含 arXiv 预印本） | `https://api.openalex.org/works?search=<检索词>&per-page=10&sort=publication_date:desc` | 可用 |
| zbMATH 记录 | `https://api.zbmath.org/v1/document/_search?search_string=<检索词>&results_per_page=5` | 可用（**网页版 zbmath.org 读不了，只能用 api.zbmath.org**） |
| arXiv 摘要页 | `https://arxiv.org/abs/<编号>` | 可用；可能返回缓存副本，看结果里的 `retrieved_at`，必要时用 OpenAlex 核对最新版本 |
| arXiv 检索 | 用 WebSearch，`allowed_domains: ["arxiv.org"]` | 可用（`export.arxiv.org/api` 被 robots 拒绝，别用） |
| OEIS | `https://oeis.org/A<编号>`、`https://oeis.org/A<编号>/b<编号>.txt`（数据） | 可用 |
| Erdős 问题 | `https://www.erdosproblems.com/<编号>` | 可用；页面只给文献代号，完整书目要再去 Crossref/zbMATH 查 |

**注意 WebFetch 的结果是一个小模型读页面后的转述，可能出错。** 因此：
1. prompt 里要求"逐字给出原始字段（DOI、标题、全部作者、年份、期刊、卷页）"，不要让它概括。
2. 每条进 `refs.bib` 的文献至少用**两个来源**对上（例如 Crossref + zbMATH，或 arXiv 页 + OpenAlex），
   `note` 里写明，如 `note = {verified via Crossref and zbMATH API, 2026-12-14}`。
3. 对不上、只查到一个来源、或只有 erdosproblems 的代号 → 标"未核实"，不要凭记忆补全。
4. "是否已被解决"要查最新的：OpenAlex 按日期倒序 + WebSearch 搜近两年的 arXiv，再看 erdosproblems 的状态和讨论页。

`<检索词>` 只放数学关键词和作者名，不要放账号所有者的任何个人信息。

## 5. 新会话怎么接上

每个定时会话都从零开始，只有仓库能带信息。按 `PROTOCOL.md` 第 0 节走：
日期检查 → 挂仓库 → `bash scripts/bootstrap.sh` → 抢锁 → 读 `PROGRESS.md`、`NEEDS_HUMAN.md`、当前问题目录。
`PROGRESS.md` 最上面的状态摘要要写到"下一个会话不看聊天记录也能直接接着干"的程度：
在哪个问题、哪一步、哪个分支上有没合进 main 的工作、最后一次 CI 的结果、下一步具体做什么。
