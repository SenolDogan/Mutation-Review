# Pathogenicity Scoring Algorithm Figures

This repository contains Python scripts to generate publication-ready figures for the manuscript **"Interpreting Cancer Mutations: Pathogenicity Scoring Algorithms and Their Role in Precision Oncology"** (npj Precision Oncology).

All figures use **Times New Roman** font for consistency with journal formatting requirements and are exported at 300 DPI for high-quality printing.

---

## Figures Overview

| Figure | Script | Description |
|--------|--------|-------------|
| Figure 1 | `figure1_mutation_types.py` | Types of DNA mutations (Silent, Missense, Nonsense, Frameshift) and their effects on protein structure |
| Figure 2 | `figure2_provean_interpretation.py` | PROVEAN score distribution with threshold at -2.5 (Deleterious vs Neutral) |
| Figure 3 | `figure3_mutation_assessor_interpretation.py` | MutationAssessor score distribution and variant counts by impact category |
| Figure 4 | `figure4_revel_interpretation.py` | REVEL score distribution with threshold at 0.5 (Benign vs Disease-Causing) |

---

## Requirements

- **Python** 3.7+
- **matplotlib** (for plotting)
- **numpy** (for data generation)

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage

Run each script individually to generate its corresponding figure:

```bash
# Generate Figure 1: Mutation types diagram
python figure1_mutation_types.py

# Generate Figure 2: PROVEAN interpretation
python figure2_provean_interpretation.py

# Generate Figure 3: MutationAssessor interpretation
python figure3_mutation_assessor_interpretation.py

# Generate Figure 4: REVEL interpretation
python figure4_revel_interpretation.py
```

Or generate all figures at once:

```bash
python figure1_mutation_types.py && python figure2_provean_interpretation.py && python figure3_mutation_assessor_interpretation.py && python figure4_revel_interpretation.py
```

Figures are saved to the `figures/` directory (one level above the `code/` folder) with the following filenames:

- `Figure1_mutation_types.png`
- `Figure2_PROVEAN_Interpretation.png`
- `Figure3_MutationAssessor_Interpretation.png`
- `Figure4_REVEL_Interpretation.png`

---

## Figure Details

### Figure 1: Mutation Types
Schematic diagram illustrating five mutation scenarios:
- **Normal DNA**: Baseline sequence
- **Silent Mutation** (TTA→TTG): No amino acid change (Leu→Leu)
- **Missense Mutation** (TTA→TCA): Amino acid substitution (Leu→Ser)
- **Nonsense Mutation** (TTA→TGA): Premature stop codon
- **Frameshift Mutation**: 1 bp deletion causing reading frame shift

### Figure 2: PROVEAN
- **Threshold**: -2.5 (scores ≤ -2.5 = Deleterious, > -2.5 = Neutral)
- **Specialization**: Handles INDELs and complex mutations
- **Reference**: Choi Y, Chan AP. PROVEAN web server. *Nucleic Acids Res.* 2015.

### Figure 3: MutationAssessor
- **Score range**: 0–1 with four categories (Neutral, Low, Medium, High)
- **Panel A**: Density distribution by impact category
- **Panel B**: Variant counts (500, 300, 200, 100)
- **Reference**: Reva B, et al. MutationAssessor. *Nucleic Acids Res.* 2011.

### Figure 4: REVEL
- **Threshold**: 0.5 (scores < 0.5 = Likely Benign, ≥ 0.5 = Likely Disease-Causing)
- **Methodology**: Ensemble of 13 pathogenicity prediction algorithms
- **Reference**: Ioannidis NM, et al. REVEL. *Am J Hum Genet.* 2016.

---

## License

MIT License. Adapt as needed for your project.

---

## Citation

If you use these figures or scripts in your work, please cite the original manuscript:

> *Interpreting Cancer Mutations: Pathogenicity Scoring Algorithms and Their Role in Precision Oncology*. npj Precision Oncology.
