# 001 代码与数据

- `verify.py`：独立核对。`python3 -I verify.py data/*.json` 检查每个见证图是简单平面三角剖分、最小度 ≥ 5、度数重复数等于下界 max{12, ⌈(n+12)/3⌉}。
- `family.py`：`python3 family.py T data/base_n*.json` 对每个基图插入 0..T 个周期并逐个核对。
- `flip_search.py`：翻边模拟退火，找给定 n 的例子（`python3 flip_search.py n 种子数`，结果写到 /tmp/mp/）。
- `cap_search.py`：固定中间周期管、只翻帽子区域的边，找基图。
- `tube_enum.py`：枚举环长 3–6、周期 1–3 的带型组合，找每周期度数 {5,6,7} 各占三分之一的周期管。
- `data/small_n{n}.json`（12 ≤ n ≤ 42，n ≠ 13）与 `data/base_n{n}.json`（43 ≤ n ≤ 48）：见证图，格式为 darts 列表 [x, y, z]（有向面 (x, y, z)）。
