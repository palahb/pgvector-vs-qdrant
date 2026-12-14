# Target journal check: Information Systems (Elsevier), updated 14 December 2026

On 27 November the journal's Guide for Authors could not be read (ScienceDirect answered HTTP 403). On 13 December the author saved the guide as a PDF
(`kaynaklar/Guide for authors - Information Systems - ISSN 0306-4379 _ ScienceDirect.com by Elsevier.pdf` in the workspace, 18 pages, printed 13 December 2026), and this note compares
the manuscript with it. Everything below is read from that file. The manuscript was compiled with Tectonic 0.17.0 (`paper/OVERLEAF.md`).

## What the guide says and where the manuscript stands

| Rule of the guide | Manuscript | State |
|---|---|---|
| Scope: data management, systems papers must be serious about experimentation on real systems | experimental comparison of two database systems on real hardware | in scope |
| No stated length limit; use tables sparingly and do not repeat results in tables | 30 pages in the 12 pt preprint layout, **15 pages in the journal's two-column layout** (median article 2014--2019: 16 pages); 9 tables, detail in the supplement | met |
| Abstract at most 250 words | 246 | met |
| 1 to 7 keywords, not multi-word with ``and''/``of'' | 7 | met |
| Highlights required: 3 to 5 bullets, at most 85 characters, a **separate editable file** with ``highlights'' in its name | five bullets (71 to 79 characters) in the manuscript and in `paper/highlights.txt` | met (convert to .docx if the portal needs it) |
| Single anonymized review | names and repository link kept | nothing to remove |
| LaTeX: use the Elsevier template, submit the .tex source and a PDF | `elsarticle`, `paper/main.tex` and `paper/supplement.tex` | met |
| Tables as editable text, no vertical rules or shading | text tables; vertical rules **removed** on 14 December | met |
| Figures as separate files, a caption with a brief title and a description, vector formats preferred | PDF figures, captions with title and description | met; rename the files on upload (Figure_1, Figure_2, ...) |
| References: numbers in square brackets, numbered in the order of appearance, journal names abbreviated (LTWA), DOI | **reordered** by first citation, rewritten in Elsevier style, journal names abbreviated, 11 DOIs added (each checked in Crossref) | met on 14 December |
| SI units | ms, s, GB, MB/s; a few sizes are in GiB (binary), which is an IEC unit and not SI | **minor deviation**, left as is (the sizes come from byte counts) |
| Title page: author names, affiliation with full postal address and country, **corresponding author with e-mail** | postal address and a corresponding-author mark added on 14 December | authors to confirm (marked `% AUTHORS:`) |
| Declaration of competing interests, funding, CRediT, generative-AI declaration | sections present; CRediT statement **not yet in the manuscript** | authors to supply |
| Research data: **Option C**, deposit the data in a repository and give the link at submission (or state why not) | ``on request'' | **not met**, the authors have to deposit the raw results (about 3 GB) |
| Supplementary material: encouraged, submitted with the manuscript, published as received, only changeable at revision | `paper/supplement.tex`, cited by name in the manuscript | met |
| Co-submission of data or methods to Data in Brief or MethodsX | not done | optional |

## Still needed from the authors
The corresponding author and the order of the authors, the postal address, the CRediT statement, the competing-interest and funding declarations, the generative-AI
attestation (`paper/ai_use_statement.md`), the data deposit with its DOI, and the portal steps (separate highlights file, figure file names, the cover letter).
