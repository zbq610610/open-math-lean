# PROGRESS

## 当前状态（每轮收尾时更新这一段）

- **更新时间：** 2026-12-15（001 扩展 k=1 会话，锁已释放）
- **当前问题：** `problems/001-mp-spread/`，开始日期 2026-12-14
- **当前步骤：** 第 6–8 步完成到 AI 能做的部分：论文改完 3 轮，复现材料已整理，`submission/CHECKLIST.md` 已写；剩下的都要人：核对证明、署名、同意发 Release
- **上一轮做了什么：** 复核合进 main；Grünbaum–Motzkin 1963 补第二来源；写英文论文 `paper/main.tex`，三轮独立审稿修改（第 2 轮抓到一处改稿引入的不等号错误，已改），云端编译通过（"Paper build" 工作流）
- **扩展进展（未复核）：** δ=5、k=1：插入引理证明草稿已写（一轮 AI 审稿无错）；由文献得 MP(14,5,1)=14、MP(18,5,1)=16；找到环长 4 的周期管和 n=31–34 的基图，n≥30 时 n≢2 (mod 4) 的上界例子已有；n=24 取到 CSZ 例 14 的 18；n≡2 (mod 4) 疑似有障碍（猜想：只含 5、7 度的三角剖分要求 n≡0 mod 4）。见 `problems/001-mp-spread/extension-k1/NOTES.md`
- **下一步：** 等用户决定是否发 Release（对外公开）；期刊（E-JC、Elsevier）都要求人类作者核实 AI 得到的证明，见 `problems/001-mp-spread/submission/CHECKLIST.md`。在等的同时可以开始下一个题目或做 001 的扩展（δ=5、k≥1 的大 n）
- **未合进 main 的分支：** 无
- **卡点：** 无

## 成果一览

| 问题 | 状态 | 已复核结论 | Lean | 论文 | DOI |
|---|---|---|---|---|---|
| 001 MP(n,5,0) | 已复核，论文已改 3 轮 | n≥12、n≠13 时 = max{12,⌈(n+12)/3⌉} | 下界已形式化 | `problems/001-mp-spread/paper/main.tex` | — |

## 工作日志（新的写在最上面）

- 2026-12-15 001 扩展 k=1：插入引理证明草稿 + 独立 AI 审稿（无数学错误，缺口已补）；201 个图用 C 程序复查；引用 Dutour Sikirić–Deza–Shtogrin 得 n=14、18 的精确值。

- 2026-12-15 001 扩展 k=1：周期管（环长 4，度数 5,5,7,7）、基图 n=30–35、小阶例子；插入检查到 t≤30（186 个图）；n=24 达到 18；提出 n≡2 (mod 4) 的猜想。均未复核。

- 2026-12-15 001 第 8 步：`submission/CHECKLIST.md`（E-JC 首选，Discrete Math、Bull. ICA 备选；E-JC 与 Elsevier 的 AI 政策都要求人核实证明）、投稿信草稿。
- 2026-12-15 001 第 6–7 步：英文论文初稿 + 三轮独立审稿修改（REVISIONS.md），加 LaTeX 编译工作流；整理 README 复现说明；补 GM1963、BE2016 的第二来源。

- 2026-12-15 001 第 5 步复核：Lean 陈述一致性审查、两轮对抗审查、C 独立复算均通过，小问题已改；补 `target_step_iter`。

- 2026-12-15 001：周期管 + 基图 + 小阶例子，候选定理 MP(n,5,0)=max{12,⌈(n+12)/3⌉}（n≥12，n≠13），计算已独立核对，待复核；写 `03-roadmap.md`、`04-results.md`。

- 2026-12-14 按用户要求（竞争小、体量适中）收窄 001 的目标：主目标只做 δ=5、k=0，扩展只做 δ=5、k≥1 的大 n，δ=3、4 删去；写明退路。

- 2026-12-14 选题会话：写 `problems/CANDIDATES.md`（8 个候选，Erdős 题全部因已有人在做而放弃），选定 `001-mp-spread`，写 `01-selection.md`、`02-literature.md`、`refs.bib` 和探索脚本 `code/flip_search.py`。

- 2026-12-14 环境打通：CI 检查循环（`scripts/ci_wait.sh`，一次约 2 分钟，已用故意出错的提交验证能读出报错位置）、Actions 缓存、`bootstrap.sh` 修正、文献查询办法（`docs/DUET_WORKFLOW.md`）。

- 2026-12-14 搭建会话：仓库骨架、规则文件 `PROTOCOL.md`、严格检查 `scripts/check.sh`。
