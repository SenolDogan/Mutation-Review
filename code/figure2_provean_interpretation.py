#!/usr/bin/env python3
"""
BIB-26-1746 Figure 1A (schematic). Historical PROVEAN guide threshold only.
Not an original patient cohort or board decision rule.

Figure 2: Interpretation of PROVEAN Scores for Protein Variant Classification

This script generates a density histogram visualizing the distribution of PROVEAN
(Protein Variation Effect Analyzer) scores for genetic variants. PROVEAN uses a
threshold of -2.5 to classify variants as either "Deleterious" or "Neutral".

Key Features:
- Threshold: -2.5 (scores ≤ -2.5 = Deleterious, scores > -2.5 = Neutral)
- Score Range: Typically -10 to +5 (continuous scale)
- Specialization: Handles INDELs and complex mutations
- Clinical Relevance: Critical for cancer genomic profiling

PROVEAN is particularly valuable for analyzing insertions and deletions (INDELs),
which are common and often highly disruptive in cancer.

Dependencies: matplotlib, numpy
Output: figures/Figure2_PROVEAN_Interpretation.png (300 DPI, publication-ready)

Reference: Choi Y, Chan AP. PROVEAN web server. Nucleic Acids Res. 2015.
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
OUTPUT_PATH = SCRIPT_DIR.parent / "figures" / "Figure2_PROVEAN_Interpretation.png"
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)


def create_figure2():
    """Generate the PROVEAN score distribution histogram."""
    plt.rcParams['axes.unicode_minus'] = False

    # Simulated score distributions (representative of cancer genomics datasets)
    np.random.seed(42)
    deleterious = np.random.normal(-4, 1.2, 800)
    neutral = np.random.normal(0.5, 1.5, 800)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(deleterious, bins=40, density=True, alpha=0.7, color='#E74C3C',
            label='Deleterious Variants', edgecolor='darkred')
    ax.hist(neutral, bins=40, density=True, alpha=0.7, color='#3498DB',
            label='Neutral Variants', edgecolor='darkblue')
    ax.axvline(x=-2.5, color='black', linestyle='--', linewidth=2, label='Threshold (-2.5)')

    # Axis labels
    ax.set_xlabel('PROVEAN Score', fontproperties=TNR_BOLD)
    ax.set_ylabel('Density', fontproperties=TNR_BOLD)
    ax.set_xlim(-8, 4)
    ax.legend(loc='upper right', prop=TNR)
    ax.grid(True, alpha=0.3)

    # Tick labels
    for label in ax.get_xticklabels() + ax.get_yticklabels():
        label.set_fontproperties(TNR)

    # Annotations
    ax.annotate('Deleterious\n(Score ≤ -2.5)', xy=(-5, 0.25), fontproperties=TNR,
                bbox=dict(boxstyle='round,pad=0.5', facecolor='#FADBD8', edgecolor='gray'))
    ax.annotate('Threshold\n-2.5', xy=(-2.5, 0.35), fontproperties=TNR,
                bbox=dict(boxstyle='round,pad=0.5', facecolor='#FCF3CF', edgecolor='gray'))
    ax.annotate('Neutral\n(Score > -2.5)', xy=(1, 0.2), fontproperties=TNR,
                bbox=dict(boxstyle='round,pad=0.5', facecolor='#D6EAF8', edgecolor='gray'))

    plt.tight_layout()
    plt.savefig(OUTPUT_PATH, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f"Saved: {OUTPUT_PATH}")


if __name__ == '__main__':
    create_figure2()
