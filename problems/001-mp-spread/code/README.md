# 001 代码与数据

- `verify.py`：独立核对。`python3 -I verify.py data/*.json` 检查每个见证图是简单平面三角剖分、最小度 ≥ 5、度数重复数等于下界 max{12, ⌈(n+12)/3⌉}。
- `family.py`：`python3 family.py T data/base_n*.json` 对每个基图插入 0..T 个周期并逐个核对。T = 30 时 186 个图（n 到 228）全部通过（2026-12-15，用时不到 1 秒）。顶点编号：环 R_k 的点 x_{k,i} 编号为 3k+i，基图里 m = 1 表示长度 4 的管（环 R_0…R_4，点 0–14）。
- `flip_search.py`：翻边模拟退火，找给定 n 的例子（`python3 flip_search.py n 种子数`，结果写到 /tmp/mp/）。
- `cap_search.py`：固定中间周期管、只翻帽子区域的边，找基图。
- `tube_enum.py`：枚举环长 3–6、周期 1–3 的带型组合，找每周期度数 {5,6,7} 各占三分之一的周期管。
- `data/small_n{n}.json`（12 ≤ n ≤ 42，n ≠ 13）与 `data/base_n{n}.json`（43 ≤ n ≤ 48）：见证图，格式为 darts 列表 [x, y, z]（有向面 (x, y, z)）。
- `independent/verify.c`：第二份独立核对程序（C，复核时由一个没看过 Python 代码的子代理写的）。方法不同：不用旋转系统，而是检查面表、每条边恰在两个面、点的链环是单圈，并用 Euler 示性数和"挖去一面后的塌缩测试"两种办法判定球面。用法：`gcc -O2 -o v independent/verify.c && sh independent/tojson.sh data/base_n43.json | ./v`。
