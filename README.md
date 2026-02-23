# Mutation-Review

Python scripts to generate publication-ready figures for the manuscript **"Interpreting Cancer Mutations: Pathogenicity Scoring Algorithms and Their Role in Precision Oncology"** (npj Precision Oncology).

## Repository Structure

```
Mutation-Review/
├── README.md                 # This file
├── code/                     # Figure generation scripts
│   ├── README.md             # Detailed documentation
│   ├── requirements.txt      # Python dependencies
│   ├── figure1_mutation_types.py
│   ├── figure2_provean_interpretation.py
│   ├── figure3_mutation_assessor_interpretation.py
│   └── figure4_revel_interpretation.py
└── figures/                  # Generated figures (created when scripts run)
```

## Quick Start

```bash
# Clone the repository
git clone https://github.com/SenolDogan/Mutation-Review.git
cd Mutation-Review

# Install dependencies
pip install -r code/requirements.txt

# Generate all figures (from repository root)
cd code
python figure1_mutation_types.py
python figure2_provean_interpretation.py
python figure3_mutation_assessor_interpretation.py
python figure4_revel_interpretation.py
```

Figures are saved to the `figures/` directory at 300 DPI with Times New Roman font.

## Figures

| Figure | Description |
|--------|-------------|
| **Figure 1** | Types of DNA mutations (Silent, Missense, Nonsense, Frameshift) |
| **Figure 2** | PROVEAN score distribution (threshold -2.5) |
| **Figure 3** | MutationAssessor score distribution and variant counts |
| **Figure 4** | REVEL score distribution (threshold 0.5) |

See [code/README.md](code/README.md) for detailed documentation.

## License

MIT License
