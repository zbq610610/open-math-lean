# 02 文献核查

核查日期 2026-12-14。每条至少两个来源对上才算"已核实"。

## 已核实

1. **Caro, Škrekovski, Zarb. Spreads of degrees in maximal planar graphs — an exposition. arXiv:2610.11395 (2026-10-08, v1).** 来源：arXiv 摘要页；OpenAlex（DOI 10.48550/arxiv.2610.11395，日期 2026-10-08）。内容（读 PDF 正文）：Theorem 12(ii) 下界 ⌈(n+12)/3⌉；§3.2 n≡0 (mod 3)、24≤n≤48 取等，n>48 开放；Theorem 17 一般构造 n/3+O(√n)；Theorem 1 给出所有 (δ,k) 的渐近值，精确值全部开放；Table 1、2 只含 δ = 3、4（2026-12-15 再读确认）；Example 14 给出 MP(24,5,0) = 12，同一个例子里还说 k = 1 时 MP(24,5,1) ≥ 18（取等序列 5^18 7^6）；k ≥ 1 的下界是 Theorem 12(i)（2026-12-15 读 arxiv.org PDF 复核）。另：DeVos–Georgakopoulos–Mohar–Šámal arXiv:0905.3504（v3，2010-05-06，arXiv 页面上没有期刊信息）摘要：给定 5、7 以外各边数的面数时，存在无穷多对 (p5, p7) 可由简单凸多面体实现；具体前提条件没读正文，论文里只作一般性转述。
2. **Caro, Škrekovski, Zarb. Spreads of degrees in graphs. arXiv:2609.19762 (2026-09-17, v1).** 来源：arXiv 摘要页；OpenAlex（DOI 10.48550/arxiv.2609.19762）。内容：一般下界 Theorem 2；MOP(n,2) ≥ ⌈(4n+10)/9⌉、n≡2 (mod 18) 取等（Theorem 17, 20, 21）。
3. **Caro, Lauri, Zarb. Notes on spreads of degrees in graphs. Bull. Inst. Combin. Appl. 85 (2019) 79–91.** 来源：期刊重印本 PDF（BICA 卷 85 页面）；OpenAlex（arXiv:1806.08303，卷 85 页 79–91）。内容：Problem 2 "Determine MP(n, δ, k) for δ = 3, 4, 5 and k ≥ 0."
4. **Allen, Keevash, Sudakov, Verstraëte. Turán numbers of bipartite graphs plus an odd cycle. J. Combin. Theory Ser. B 106 (2014) 134–162.** 来源：Crossref（DOI 10.1016/j.jctb.2014.01.007）；arXiv:1210.3805。只在放弃 Erdős #614 的理由里用到。

6. **Grünbaum, Motzkin. The number of hexagons and the simplicity of geodesics on certain polyhedra. Canad. J. Math. 15 (1963) 744–751, DOI 10.4153/CJM-1963-071-3.** 来源：zbMATH 0121.37605；OpenAlex W2329714975（书目对上，2026-12-15）。内容：富勒烯对每个偶数 n ≥ 20 存在，n = 22 除外。正文之前从 Cambridge PDF 读过；第二来源 Yang–Zhang–Lin, arXiv:1503.01900 引言逐字写"a fullerene graph on n vertices exists for every even n ≥ 20 except n = 22 [4]"，[4] 即本文。用途：n = 13 时度数必为 5¹²6¹，对偶是 22 个点的富勒烯，不存在。

## 只有一个来源（未核实）

5. **Caro, Zarb. Spreads of degrees in maximal d-degenerate graphs. arXiv:2612.16300 (2026-12-10).** 只从 OpenAlex 查到（arXiv 摘要页被访问限速）。摘要不涉及极大平面图，说明原作者组 12 月的工作还没做 MP(n,5,0) 的精确值。下次会话再从 arXiv 核一次。

## 还要查（下一步）

- **Eberhard 型实现定理（关键，内容未核实）。** Buchstaber–Erokhovets, *Fullerenes, polytopes and toric topology*, arXiv:1609.02949（书目 2026-12-15 经 OpenAlex W2528921638 对上；正式版 DOI 10.1142/9789813226579_0002），Theorem 2.17 第二条："if p3 = p4 = 0 then any sequence (p_k | k ≥ 3, p6 ≥ 8) is 3-realizable"，引其文献 [26]（参考文献表没读到）。2026-12-15 再查：
  - 最可能的原始出处 Grünbaum, *Some analogues of Eberhard's theorem on convex polytopes*, Israel J. Math. 6 (1968) 398–411, DOI 10.1007/BF02771220：**书目已核实**（zbMATH 0174.53702 + OpenAlex），但两处都没有摘要或评论，Springer 页面打不开，正文没读到，所以"p6 ≥ 8"这条是否出自此文、条件是否一字不差，**仍未核实**。
  - 换源核对都没找到这条：Wikipedia / HandWiki 的 Eberhard 定理条目（只有 Barnette 1969 的下界 p6 ≥ 2 + p3/2 − p5/2 − Σ_{i>6} p_i，在 p3 = 0、p5 = 12 + Σ(k−6)p_k 时为负，不矛盾）、Grünbaum–Motzkin, Canad. J. Math. 15 (1963) 744–751（只有 p5 = 12 的情形）、arXiv:1610.07575、arXiv:1501.03801、arXiv:1901.00768。
  - **处理：** 按 PROTOCOL 不凭转引下结论。主线改走 01-selection.md 里的退路：自己给出显式构造并用计算机 + Lean 验证，论文里把这条经典结果列为"据转引，亦可推出"，并请用户有机会时取得原文（已记入 NEEDS_HUMAN.md）。
- 其他可能相关：Kraeft, *Über 3-realisierbare Folgen mit beliebigen Sechseckzahlen*, J. Geom. 10 (1977) 33–45, DOI 10.1007/BF01933060（OpenAlex + zbMATH 0357.52008 书目对上，无摘要）；Jucovič, Canad. Math. Bull. 12 (1969) 31–39（只含 p_k=0, k≥7 的情形，不相关）；Barnette, J. Combin. Theory 7 (1969) 99–103（≥7 边形面至少 3 个时需要的六边形个数下界，要核对与上面那条是否矛盾）；DeVos–Georgakopoulos–Mohar–Šámal arXiv:0905.3504（固定其他面数让 p5、p7 变化，不直接回答）。
- 用于放弃 Erdős 候选的网页（erdosproblemaday.com 的 #614 页面、Zenodo 记录、GitHub 仓库）只作为"已有人在做"的证据，不进 refs.bib。

## 结论

截至 2026-12-14，MP(n,5,0) 在 n>48 时的精确值在原始出处中明确列为开放，没找到 2026 年后续解决它的文献。但如果上面的经典实现定理属实，它就是那条定理的直接推论；本题目标因此调整为用这类定理系统地定出 MP(n,δ,k) 的精确值（见 01-selection.md）。
