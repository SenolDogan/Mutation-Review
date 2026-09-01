#!/usr/bin/env python3
"""
BIB-26-1746 Figure 1B (schematic). MutationAssessor impact bands for score direction.
Not an original patient cohort or board decision rule.

Figure 3: MutationAssessor Functional Impact Score Interpretation

This script generates a two-panel figure illustrating the MutationAssessor scoring
system for predicting the functional impact of amino acid substitutions in proteins.

Panel A: Density distribution of MutationAssessor scores across four impact categories:
- Neutral (0.0-0.2): No significant functional impact expected
- Low (0.2-0.5): Minimal functional impact, likely tolerated
- Medium (0.5-0.8): Moderate functional impact, potentially disruptive
- High (0.8-1.0): High likelihood of deleterious functional impact

Panel B: Bar chart showing variant counts per impact category (500, 300, 200, 100).

Key Features:
- Score Range: 0 to 1 (continuous scale)
- Methodology: Evolutionary conservation across species comparison
- Clinical Significance: More granular assessment than binary predictors

Dependencies: matplotlib, numpy
Output: figures/Figure3_MutationAssessor_Interpretation.png (300 DPI, publication-ready)

Reference: Reva B, et al. MutationAssessor. Nucleic Acids Res. 2011.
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
TNR_BOLD = fm.FontProperties(family='Times New Roman', size=11, weight='bold')
TNR_TITLE = fm.FontProperties(family='Times New Roman', size=12, weight='bold')

SCRIPT_DIR = Path(__file__).resolve().parent
OUTPUT_PATH = SCRIPT_DIR.parent / "figures" / "Figure3_MutationAssessor_Interpretation.png"
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)


def create_figure3():
    """Generate the MutationAssessor two-panel figure."""
    plt.rcParams['axes.unicode_minus'] = False

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    # Panel A: Score distribution by impact category
    np.random.seed(42)
    neutral_vals = np.random.beta(2, 8, 400)
    low_vals = np.random.uniform(0.2, 0.5, 300)
    medium_vals = np.random.uniform(0.5, 0.8, 200)
    high_vals = np.random.beta(8, 2, 100)

    ax1.hist(neutral_vals, bins=25, density=True, alpha=0.7, color='#27AE60',
             label='Neutral (0.0-0.2)', range=(0, 1), edgecolor='black', linewidth=0.5)
    ax1.hist(low_vals, bins=25, density=True, alpha=0.7, color='#F1C40F',
             label='Low (0.2-0.5)', range=(0, 1), edgecolor='black', linewidth=0.5)
    ax1.hist(medium_vals, bins=25, density=True, alpha=0.7, color='#E67E22',
             label='Medium (0.5-0.8)', range=(0, 1), edgecolor='black', linewidth=0.5)
    ax1.hist(high_vals, bins=25, density=True, alpha=0.7, color='#E74C3C',
             label='High (0.8-1.0)', range=(0, 1), edgecolor='black', linewidth=0.5)

    ax1.axvline(0.2, color='gray', linestyle='--', alpha=0.7)
    ax1.axvline(0.5, color='gray', linestyle='--', alpha=0.7)
    ax1.axvline(0.8, color='gray', linestyle='--', alpha=0.7)

    ax1.set_xlabel('MutationAssessor Score', fontproperties=TNR_BOLD)
    ax1.set_ylabel('Density', fontproperties=TNR_BOLD)
    ax1.set_title('A. Score Distribution by Impact Category', fontproperties=TNR_TITLE)
    ax1.legend(loc='upper right', prop=TNR)
    ax1.grid(True, alpha=0.3)
    ax1.set_xlim(0, 1)
    for label in ax1.get_xticklabels() + ax1.get_yticklabels():
        label.set_fontproperties(TNR)

    # Panel B: Variant count by impact category
    categories = ['Neutral', 'Low', 'Medium', 'High']
    counts = [500, 300, 200, 100]
    colors = ['#27AE60', '#F1C40F', '#E67E22', '#E74C3C']
    bars = ax2.bar(categories, counts, color=colors, edgecolor='black', linewidth=0.5)

    ax2.set_ylabel('Number of Variants', fontproperties=TNR_BOLD)
    ax2.set_title('B. Variant Count by Impact Category', fontproperties=TNR_TITLE)
    ax2.grid(True, alpha=0.3, axis='y')
    for label in ax2.get_xticklabels() + ax2.get_yticklabels():
        label.set_fontproperties(TNR)

    for bar, count in zip(bars, counts):
        ax2.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 10, str(count),
                 ha='center', va='bottom', fontproperties=TNR_BOLD)

    plt.tight_layout()
    plt.savefig(OUTPUT_PATH, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f"Saved: {OUTPUT_PATH}")


if __name__ == '__main__':
    create_figure3()
