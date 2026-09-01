# Figure-generation scripts (BIB-26-1746)

Scripts for the revised *Briefings in Bioinformatics* review **Pathogenicity Scores and Deep Learning for Somatic VUS Interpretation in Molecular Tumour Boards**.

All plots use Times New Roman and 300 DPI. Score-distribution scripts are **schematics** of commonly cited pipeline thresholds. They are not an original cohort, a new benchmark, or simulated data presented as empirical results.

## Mapping to the manuscript

| Manuscript | Script | Output (when run) |
|------------|--------|-------------------|
| Figure 1A | `figure2_provean_interpretation.py` | `figures/Figure2_PROVEAN_Interpretation.png` |
| Figure 1B | `figure3_mutation_assessor_interpretation.py` | `figures/Figure3_MutationAssessor_Interpretation.png` |
| Figure 1C | `figure4_revel_interpretation.py` | `figures/Figure4_REVEL_Interpretation.png` |
| Supplementary Figure S1 | `figure1_mutation_types.py` | `figures/Figure1_mutation_types.png` |

Submitted composites and workflow figures: `../figures/submitted/` and captions in `../legends/`.

## Requirements

Python 3.7+, matplotlib, numpy:

```bash
pip install -r requirements.txt
```

## Usage

From this `code/` directory:

```bash
python figure2_provean_interpretation.py
python figure3_mutation_assessor_interpretation.py
python figure4_revel_interpretation.py
python figure1_mutation_types.py
```

## Panel notes

**Figure 1A / PROVEAN.** Guide threshold −2.5 (scores ≤ −2.5 often called deleterious). Version- and gene-dependent. Choi & Chan, *Bioinformatics* 2015.

**Figure 1B / MutationAssessor.** Qualitative impact bands for illustration of score direction.

**Figure 1C / REVEL.** Guide 0.5 often used for rare-missense triage. Ensemble of component tools; not an independent vote from SIFT or PolyPhen-2. Ioannidis et al., *Am J Hum Genet* 2016.

**Supplementary Figure S1.** Silent, missense, nonsense and frameshift schematics for background only.
