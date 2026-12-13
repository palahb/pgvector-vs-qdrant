# Compiling the manuscript and the supplement (to be done by the authors, in Overleaf)

The manuscript and the supplement were **not compiled** in this repository: there is no TeX installation on the machine they were written on. Their structure was
checked by script (`make verify-paper`: balanced environments, defined references, no unused label in the manuscript, no open `\todo`, 21 bibliography items all
cited), which does not replace a compile.

There are two LaTeX documents, and the journal wants both at submission (the guide for authors encourages supplementary material and publishes it as received):

* `paper/main.tex`: the manuscript (about 8,600 words, 9 tables, 2 figures, 21 references).
* `paper/supplement.tex`: the supplementary material (sections S1 and S2, tables and figures numbered with an S). The manuscript points to its subsections by name,
  for example ``supplement, `Ingestion Fairness'\,'', and not by number, so the two files do not refer to each other with `\ref`.

1. Create a project and upload `paper/main.tex`, `paper/supplement.tex` and the folder `paper/figures/` (PDFs and PNGs). Compile each file as the main document with pdfLaTeX.
2. The class is `elsarticle` (CTAN 3.5 of January 2026). Overleaf's TeX Live must have elsarticle 3.2 or later (the `\affiliation{organization=...}` form and the `highlights`
   environment need it). If it is older, replace the `\affiliation` line with `\address[hu]{Department of Computer Engineering, Hacettepe University, Ankara, Turkey}` and drop
   `highlights` into a separate file.
3. First things to look at after compiling: (a) wide tables in the single-column layout (`tab:confounders`, `tab:checklist`, `tab:causal`, `tab:caps`, `tab:caps_nvme`);
   `table*` is treated as `table` there; (b) overfull boxes from long `\texttt{}` names (`\sloppy` is set); (c) the highlights lines (at most 85 characters each);
   (d) the figures `fig:recall` and `fig:throughput` (`figure*` in one column). **Write down the number of pages of both PDFs.** Measured on 14 December 2026 with Tectonic 0.17.0 (a local TeX engine, `~/tect/tectonic -X compile main.tex`): the manuscript has 30 pages in the default `[preprint,12pt]` layout (1 highlights page, 1 title page, 24 pages of text, tables and figures, 3 pages of declarations and references), the supplement 20 pages.
4. The preprint layout (`[preprint,12pt]`, the default here) is spacious. The page count in the journal's own two-column layout can be seen with
   `\documentclass[final,5p,times,twocolumn]{elsarticle}` (measured: **15 pages**, one of them the highlights page; the median article of Information Systems in 2014--2019 has 16 printed pages). For a double-spaced review copy use `[preprint,review,12pt]`.
5. Highlights have to be submitted as a **separate editable file** with ``highlights'' in its name: `paper/highlights.txt` (five lines of at most 85 characters). Convert it to
   .docx if the portal does not take .txt.
6. The abstract must not exceed 250 words and there must be 1 to 7 keywords (both are met, checked by counting; the portal counts again).
7. The review is single anonymized, so the author block and the repository link stay in the manuscript.
8. The ACM two-column version of the older text is `paper/alt/main_acmsigconf.tex` (class `acmart`); it is a fallback and is not kept in step with later edits.
9. Before submission see `docs/ACIK_MADDELER.md`: the declarations, the research-data deposit (required by the journal) and the journal's own guide for authors need the authors.
