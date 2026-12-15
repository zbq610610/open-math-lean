# PROGRESS

## 当前状态（每轮收尾时更新这一段）

- **更新时间：** 2026-12-15（001 第 5–7 步会话）
- **当前问题：** `problems/001-mp-spread/`，开始日期 2026-12-14
- **当前步骤：** 第 6 步论文三轮修改完成，第 7 步复现材料已整理（`problems/001-mp-spread/README.md`）；下一步第 8 步投稿准备
- **上一轮做了什么：** 复核合进 main；Grünbaum–Motzkin 1963 补第二来源；写英文论文 `paper/main.tex`，三轮独立审稿修改（第 2 轮抓到一处改稿引入的不等号错误，已改），云端编译通过（"Paper build" 工作流）
- **下一步：** 第 8 步 `submission/`：选目标期刊和备选、读作者指南、按模板排版、投稿信、CHECKLIST.md（不投稿）。Release/DOI 要等用户同意（对外公开）且 Zenodo 开关打开（NEEDS_HUMAN）
- **未合进 main 的分支：** 无
- **卡点：** 无

## 成果一览

| 问题 | 状态 | 已复核结论 | Lean | 论文 | DOI |
|---|---|---|---|---|---|
| 001 MP(n,5,0) | 已复核，论文已改 3 轮 | n≥12、n≠13 时 = max{12,⌈(n+12)/3⌉} | 下界已形式化 | `problems/001-mp-spread/paper/main.tex` | — |

## 工作日志（新的写在最上面）

- 2026-12-15 001 第 6–7 步：英文论文初稿 + 三轮独立审稿修改（REVISIONS.md），加 LaTeX 编译工作流；整理 README 复现说明；补 GM1963、BE2016 的第二来源。

- 2026-12-15 001 第 5 步复核：Lean 陈述一致性审查、两轮对抗审查、C 独立复算均通过，小问题已改；补 `target_step_iter`。

- 2026-12-15 001：周期管 + 基图 + 小阶例子，候选定理 MP(n,5,0)=max{12,⌈(n+12)/3⌉}（n≥12，n≠13），计算已独立核对，待复核；写 `03-roadmap.md`、`04-results.md`。

- 2026-12-14 按用户要求（竞争小、体量适中）收窄 001 的目标：主目标只做 δ=5、k=0，扩展只做 δ=5、k≥1 的大 n，δ=3、4 删去；写明退路。

- 2026-12-14 选题会话：写 `problems/CANDIDATES.md`（8 个候选，Erdős 题全部因已有人在做而放弃），选定 `001-mp-spread`，写 `01-selection.md`、`02-literature.md`、`refs.bib` 和探索脚本 `code/flip_search.py`。

- 2026-12-14 环境打通：CI 检查循环（`scripts/ci_wait.sh`，一次约 2 分钟，已用故意出错的提交验证能读出报错位置）、Actions 缓存、`bootstrap.sh` 修正、文献查询办法（`docs/DUET_WORKFLOW.md`）。

- 2026-12-14 搭建会话：仓库骨架、规则文件 `PROTOCOL.md`、严格检查 `scripts/check.sh`。
