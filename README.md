# Mutation-Review

Figure-generation code and submitted figures for **BIB-26-1746** (revised version):

**Pathogenicity Scores and Deep Learning for Somatic VUS Interpretation in Molecular Tumour Boards**  
*Briefings in Bioinformatics*

This is the repository named in the manuscript Data availability statement. It has been updated for the reviewer revision (September 2026) so that editors and reviewers see the same figure numbering and captions as `Reviewer_BIB_Revised_Manuscript.docx`.

## What to look at first (reviewers / editors)

| File | Role |
|------|------|
| [`figures/submitted/Figure_1.png`](figures/submitted/Figure_1.png) | **Figure 1** as submitted: schematic of PROVEAN, MutationAssessor and REVEL score direction and historical pipeline thresholds. **Not** an original patient cohort. |
| [`figures/submitted/Figure_2.png`](figures/submitted/Figure_2.png) | **Figure 2**: six-step KEAP1 documentation template (NSCLC). Does **not** upgrade a VUS to Likely Oncogenic. |
| [`figures/submitted/Figure_3.png`](figures/submitted/Figure_3.png) | **Figure 3**: Layer 1 (scores) vs 2a (oncogenicity) vs 2b (actionability) vs 3 (management); gnomAD is not ACMG PM2. |
| [`legends/`](legends/) | Captions and alt-text matching the revised Word file |
| [`tables/Table_3.tsv`](tables/Table_3.tsv) | Table 3 as in the revision (task / source paper / somatic-MTB column; CHASMplus and BoostDM rows; **not** a performance league table) |
| [`REVISION.md`](REVISION.md) | Mapping from the previous npj-style figure numbers to this BIB revision |

## Manuscript Figure 1 vs these scripts

Figure 1 in the paper is a **schematic**. The Python scripts below draw illustrative score-orientation panels with commonly cited guide thresholds. They do **not** analyse a new dataset.

| Manuscript panel | Script | Note |
|------------------|--------|------|
| Figure 1A | `code/figure2_provean_interpretation.py` | Historical −2.5 guide |
| Figure 1B | `code/figure3_mutation_assessor_interpretation.py` | Impact bands |
| Figure 1C | `code/figure4_revel_interpretation.py` | Historical 0.5 guide |
| Supplementary Figure S1 | `code/figure1_mutation_types.py` | Mutation-class schematic (background / SI) |

## Quick start

```bash
git clone https://github.com/SenolDogan/Mutation-Review.git
cd Mutation-Review
pip install -r code/requirements.txt
cd code
python figure2_provean_interpretation.py
python figure3_mutation_assessor_interpretation.py
python figure4_revel_interpretation.py
python figure1_mutation_types.py
```

Generated panels are written to `figures/` at 300 DPI (Times New Roman). The files under `figures/submitted/` are the PNGs used in the BIB revision.

## Licence

MIT License
