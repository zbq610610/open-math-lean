# PROGRESS

## 当前状态（每轮收尾时更新这一段）

- **更新时间：** 2026-12-14（选题会话）
- **当前问题：** `problems/001-mp-spread/` 极大平面图的度数分布宽度（degree spread）MP(n,δ,k) 的精确值，开始日期 2026-12-14
- **当前步骤：** 第 2 步 文献核查（大部分完成，剩一条关键经典定理待核实）
- **上一轮做了什么：** 核查了 Erdős 302、160、195、840、614、1186，都已被多人或 AI 推进，放弃（理由和出处见 `problems/CANDIDATES.md`）。改选 Caro–Škrekovski–Zarb（arXiv:2610.11395，2026-10）明确列为开放的 MP(n,5,0)（n>48）。翻边搜索很快找到 n=49…150 的取等例子；随后发现一条经典 Eberhard 型实现定理（p3=p4=0 且 p6≥8 即可实现，经综述 arXiv:1609.02949 Thm 2.17 转引）很可能直接推出该结论，于是把目标放大为用这类定理定出 MP(n,δ,k) 的精确值
- **下一步：** 核实那条经典定理的原始出处和准确条件（多半是 Grünbaum, Israel J. Math. 6 (1968) 398–411，或《Convex Polytopes》第 13 章）；查 δ=3、4 对应的实现定理；然后写 `03-roadmap.md`
- **未合进 main 的分支：** 无（`claude/project-thread-hadb9r` 上只有一次故意失败的 CI 测试提交，不要合并）
- **最后一次 main 的 CI：** 6c23326 通过（run 49400736436）
- **卡点：** 无

## 成果一览

| 问题 | 状态 | 已复核结论 | Lean | 论文 | DOI |
|---|---|---|---|---|---|
| （暂无） | | | | | |

## 工作日志（新的写在最上面）

- 2026-12-14 选题会话：写 `problems/CANDIDATES.md`（8 个候选，Erdős 题全部因已有人在做而放弃），选定 `001-mp-spread`，写 `01-selection.md`、`02-literature.md`、`refs.bib` 和探索脚本 `code/flip_search.py`。

- 2026-12-14 环境打通：CI 检查循环（`scripts/ci_wait.sh`，一次约 2 分钟，已用故意出错的提交验证能读出报错位置）、Actions 缓存、`bootstrap.sh` 修正、文献查询办法（`docs/DUET_WORKFLOW.md`）。

- 2026-12-14 搭建会话：仓库骨架、规则文件 `PROTOCOL.md`、严格检查 `scripts/check.sh`。
