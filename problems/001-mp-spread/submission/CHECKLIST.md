# 001 投稿准备清单（PROTOCOL 第 8 步；不投稿、不发 arXiv）

更新：2026-12-15。

## 目标期刊

1. **首选：The Electronic Journal of Combinatorics (E-JC)。** 免费开放获取，组合学短文常见去处，无页数限制。投稿要求（2026-12-15 读 combinatorics.org 投稿页）：
   - 初投只交 PDF；录用后用 e-jc.sty 排版（不得改样式文件），LaTeX 与参考文献放一个文件。
   - 摘要：先背景再列出主要新结果，不用公式编号和未展开的引用，另交一份 HTML 版摘要。
   - 投稿时逐条确认：未发表、未一稿多投；作者自己的文字；遵守 AI 政策；三个月内没有向 E-JC 投过别的稿。
   - **AI 政策（关键）：** 用 AI 得到的证明，作者必须自己重写并能核实每一步，否则不要投；"主要由 AI 写、没有经人彻底核查的论文不会被接受"。
2. **备选 A：Discrete Mathematics（Elsevier）。** Elsevier 生成式 AI 政策（2026-12-15 读 elsevier.com）：可用 AI 辅助写代码、分析数据、润色；不得在作者没有真实智力贡献的情况下生成稿件内容；AI 不能当作者（作者责任只能由人承担）；须在稿中附 AI 声明，若 AI 是研究方法的一部分，要在方法部分写明工具名、版本、开发者。期刊自己的格式要求**尚未核实**。
3. **备选 B：Bulletin of the ICA。** 原始问题（Caro–Lauri–Zarb 2019, Problem 2）发表在这里，主题对口。投稿要求和 AI 政策**尚未核实**。

## 投稿前必须由人完成（阻塞项）

- [ ] **人工核对全部证明。** 三个期刊的规定都要求人类作者对内容负责、核实每一步；E-JC 明确要求作者自己重写并核实 AI 得到的证明。账号所有者（或合作者）需要读懂并重写第 2–4 节，尤其是插入引理（引理 5），它只有手写证明和 t ≤ 30 的计算核对。
- [ ] **作者署名与单位**：`paper/main.tex` 里的 `[Author name]`。
- [ ] **AI 使用声明**按最终作者情况改写（下文有草稿）；"人工尚未核对证明"一句在人核对之后才能删。
- [ ] **仓库地址和 DOI**：脚注 `[Repository URL and DOI to be added.]`。发 Release 前需要账号所有者同意（对外公开），Zenodo 开关见 NEEDS_HUMAN.md。
- [ ] 确认 E-JC 三个月规则、无一稿多投。

## 可以由 AI 继续准备的

- [x] 论文三轮修改完成（`paper/REVISIONS.md`），LaTeX 编译通过（GitHub Actions "Paper build"）。
- [x] 复现材料与说明（`../README.md`、`../code/README.md`）。
- [x] MSC 与关键词（见下）。
- [x] 投稿信草稿（`cover-letter.md`）。
- [ ] 改用 e-jc.sty 排版的版本（录用后才需要；样式文件可从 combinatorics.org 取得）。
- [ ] HTML 版摘要（E-JC 要求，投稿时填）。

## MSC 2020 与关键词

- 05C10（平面图；图论的几何与拓扑方面），05C07（顶点度）。
- Keywords: maximal planar graph; triangulation; repetition number; degree sequence; minimum degree five; fullerene.

## AI 声明草稿（按最终情况修改）

> The results, proofs, computer search, Lean formalization and first drafts of this paper were produced with an AI system (Claude, Anthropic). [Describe the human authors' verification and rewriting here.] All computational checks can be reproduced with the code and data in the accompanying repository.
