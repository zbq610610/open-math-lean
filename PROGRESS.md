# PROGRESS

## 当前状态（每轮收尾时更新这一段）

- **更新时间：** 2026-12-14（环境打通会话）
- **当前问题：** 尚未选题
- **当前步骤：** 第 1 步 选题
- **上一轮做了什么：** 打通了这个云端环境里的工作流程：Lean 检查改为推送后用 `scripts/ci_wait.sh` 读 GitHub CI 结果（本地缓存被拦，不能 `lake build`）；`bootstrap.sh` 不再卡在缓存下载，改为拉 Mathlib 源码供查引理；文献核查改用 WebFetch，各数据库地址模板已实测并写进 `docs/DUET_WORKFLOW.md`
- **下一步：** 先读 `docs/DUET_WORKFLOW.md`；然后建 `problems/CANDIDATES.md`，列 5–10 个候选问题并评估，选定第一个
- **未合进 main 的分支：** 无（`claude/project-thread-hadb9r` 上只有一次故意失败的 CI 测试提交，不要合并）
- **最后一次 main 的 CI：** 见本次提交的 CI；收尾时会确认为通过
- **卡点：** 无

## 成果一览

| 问题 | 状态 | 已复核结论 | Lean | 论文 | DOI |
|---|---|---|---|---|---|
| （暂无） | | | | | |

## 工作日志（新的写在最上面）

- 2026-12-14 环境打通：CI 检查循环（`scripts/ci_wait.sh`，一次约 2 分钟，已用故意出错的提交验证能读出报错位置）、Actions 缓存、`bootstrap.sh` 修正、文献查询办法（`docs/DUET_WORKFLOW.md`）。

- 2026-12-14 搭建会话：仓库骨架、规则文件 `PROTOCOL.md`、严格检查 `scripts/check.sh`。
