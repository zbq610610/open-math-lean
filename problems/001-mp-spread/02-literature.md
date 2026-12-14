# 02 文献核查

核查日期 2026-12-14。每条至少两个来源对上才算"已核实"。

## 已核实

1. **Caro, Škrekovski, Zarb. Spreads of degrees in maximal planar graphs — an exposition. arXiv:2610.11395 (2026-10-08, v1).** 来源：arXiv 摘要页；OpenAlex（DOI 10.48550/arxiv.2610.11395，日期 2026-10-08）。内容（读 PDF 正文）：Theorem 12(ii) 下界 ⌈(n+12)/3⌉；§3.2 n≡0 (mod 3)、24≤n≤48 取等，n>48 开放；Theorem 17 一般构造 n/3+O(√n)；Theorem 1 给出所有 (δ,k) 的渐近值，精确值全部开放；Table 2 列出 n≤30 的未定阶数。
2. **Caro, Škrekovski, Zarb. Spreads of degrees in graphs. arXiv:2609.19762 (2026-09-17, v1).** 来源：arXiv 摘要页；OpenAlex（DOI 10.48550/arxiv.2609.19762）。内容：一般下界 Theorem 2；MOP(n,2) ≥ ⌈(4n+10)/9⌉、n≡2 (mod 18) 取等（Theorem 17, 20, 21）。
3. **Caro, Lauri, Zarb. Notes on spreads of degrees in graphs. Bull. Inst. Combin. Appl. 85 (2019) 79–91.** 来源：期刊重印本 PDF（BICA 卷 85 页面）；OpenAlex（arXiv:1806.08303，卷 85 页 79–91）。内容：Problem 2 "Determine MP(n, δ, k) for δ = 3, 4, 5 and k ≥ 0."
4. **Allen, Keevash, Sudakov, Verstraëte. Turán numbers of bipartite graphs plus an odd cycle. J. Combin. Theory Ser. B 106 (2014) 134–162.** 来源：Crossref（DOI 10.1016/j.jctb.2014.01.007）；arXiv:1210.3805。只在放弃 Erdős #614 的理由里用到。

## 只有一个来源（未核实）

5. **Caro, Zarb. Spreads of degrees in maximal d-degenerate graphs. arXiv:2612.16300 (2026-12-10).** 只从 OpenAlex 查到（arXiv 摘要页被访问限速）。摘要不涉及极大平面图，说明原作者组 12 月的工作还没做 MP(n,5,0) 的精确值。下次会话再从 arXiv 核一次。

## 还要查（下一步）

- **Eberhard 型实现定理（关键，未核实）。** Buchstaber–Erokhovets, *Fullerenes, polytopes and toric topology*, arXiv:1609.02949，Theorem 2.17 第二条："if p3 = p4 = 0 then any sequence (p_k | k ≥ 3, p6 ≥ 8) is 3-realizable"，引其文献 [26]（参考文献表这次没读到）。最可能的原始出处是 Grünbaum, *Some analogues of Eberhard's theorem on convex polytopes*, Israel J. Math. 6 (1968) 398–411, DOI 10.1007/BF02771220（scilit 查到书目，无摘要，内容未读）。另一来源 arXiv:1901.00768 没有这条。**下一会话第一件事：读到原文或 Grünbaum《Convex Polytopes》第 13 章，核对准确条件。**
- 其他可能相关：Kraeft, *Über 3-realisierbare Folgen mit beliebigen Sechseckzahlen*, J. Geom. 10 (1977) 33–45, DOI 10.1007/BF01933060（OpenAlex + zbMATH 0357.52008 书目对上，无摘要）；Jucovič, Canad. Math. Bull. 12 (1969) 31–39（只含 p_k=0, k≥7 的情形，不相关）；Barnette, J. Combin. Theory 7 (1969) 99–103（≥7 边形面至少 3 个时需要的六边形个数下界，要核对与上面那条是否矛盾）；DeVos–Georgakopoulos–Mohar–Šámal arXiv:0905.3504（固定其他面数让 p5、p7 变化，不直接回答）。
- 用于放弃 Erdős 候选的网页（erdosproblemaday.com 的 #614 页面、Zenodo 记录、GitHub 仓库）只作为"已有人在做"的证据，不进 refs.bib。

## 结论

截至 2026-12-14，MP(n,5,0) 在 n>48 时的精确值在原始出处中明确列为开放，没找到 2026 年后续解决它的文献。但如果上面的经典实现定理属实，它就是那条定理的直接推论；本题目标因此调整为用这类定理系统地定出 MP(n,δ,k) 的精确值（见 01-selection.md）。
