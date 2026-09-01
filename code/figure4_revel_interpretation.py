#!/usr/bin/env python3
"""
BIB-26-1746 Figure 1C (schematic). Historical REVEL 0.5 guide for rare-missense triage.
Not an original patient cohort or board decision rule.

Figure 4: REVEL Score Interpretation for Variant Classification

This script generates a density histogram visualizing the distribution of REVEL
(Rare Exome Variant Ensemble Learner) scores for genetic variants. REVEL uses a
threshold of 0.5 to distinguish between "Likely Benign" and "Likely Disease-Causing"
variants.

Key Features:
- Threshold: 0.5 (scores < 0.5 = Likely Benign, scores ≥ 0.5 = Likely Disease-Causing)
- Score Range: 0 to 1 (continuous scale)
- Methodology: Ensemble of 13 different algorithms (MutPred, FATHMM, VEST, PolyPhen,
  SIFT, PROVEAN, MutationAssessor, MutationTaster, LRT, GERP, SiPhy, phyloP, phastCons)
- Clinical Significance: More reliable than individual tools for rare variants

REVEL integrates multiple pathogenicity predictors to overcome limitations of
single algorithms and achieve more robust predictions.

Dependencies: matplotlib, numpy
Output: figures/Figure4_REVEL_Interpretation.png (300 DPI, publication-ready)

Reference: Ioannidis NM, et al. REVEL: An ensemble method for predicting the
pathogenicity of rare missense variants. Am J Hum Genet. 2016.
Author: Review Manuscript - Pathogenicity Scoring Algorithms
License: MIT (adapt as needed for your project)
"""

import matplotlib
matplotlib.use('Agg')
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
from pathlib import Path

# Times New Roman for publication consistency
TNR = fm.FontProperties(family='Times New Roman', size=10)
TNR_BOLD = fm.FontProperties(family='Times New Roman', size=12, weight='bold')

SCRIPT_DIR = Path(__file__).resolve().parent
OUTPUT_PATH = SCRIPT_DIR.parent / "figures" / "Figure4_REVEL_Interpretation.png"
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)


def create_figure4():
    """Generate the REVEL score distribution histogram."""
    plt.rcParams['axes.unicode_minus'] = False

    # Simulated score distributions (representative of cancer genomics datasets)
    np.random.seed(42)
    benign = np.random.beta(2, 5, 800)
    disease = np.random.beta(8, 2, 800)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(benign, bins=40, density=True, alpha=0.7, color='#27AE60',
            label='Likely Benign Variants', edgecolor='darkgreen')
    ax.hist(disease, bins=40, density=True, alpha=0.7, color='#E74C3C',
            label='Likely Disease-Causing Variants', edgecolor='darkred')
    ax.axvline(x=0.5, color='black', linestyle='--', linewidth=2, label='Threshold (0.5)')

    ax.set_xlabel('REVEL Score', fontproperties=TNR_BOLD)
    ax.set_ylabel('Density', fontproperties=TNR_BOLD)
    ax.set_xlim(0, 1)
    ax.legend(loc='upper right', prop=TNR)
    ax.grid(True, alpha=0.3)

    for label in ax.get_xticklabels() + ax.get_yticklabels():
        label.set_fontproperties(TNR)

    # Annotations
    ax.annotate('Likely Benign\n(Score < 0.5)', xy=(0.2, 3), fontproperties=TNR,
                bbox=dict(boxstyle='round,pad=0.5', facecolor='#27AE60', edgecolor='darkgreen', alpha=0.8),
                color='white', fontweight='bold')
    ax.annotate('Threshold 0.5', xy=(0.5, 2.5), fontproperties=TNR,
                bbox=dict(boxstyle='round,pad=0.5', facecolor='#FCF3CF', edgecolor='black'))
    ax.annotate('Likely Disease-Causing\n(Score ≥ 0.5)', xy=(0.7, 3), fontproperties=TNR,
                bbox=dict(boxstyle='round,pad=0.5', facecolor='#E74C3C', edgecolor='darkred', alpha=0.8),
                color='white', fontweight='bold')

    plt.tight_layout()
    plt.savefig(OUTPUT_PATH, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f"Saved: {OUTPUT_PATH}")


if __name__ == '__main__':
    create_figure4()
