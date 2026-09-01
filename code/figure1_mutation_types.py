#!/usr/bin/env python3
"""
BIB-26-1746 Supplementary Figure S1 (background / SI). Mutation-class schematic.

Figure 1: Comprehensive Mutation Analysis and Their Effects on Protein Structure

This script generates a schematic diagram illustrating five types of genetic mutations
and their impact on protein synthesis. The figure is designed for use in precision
oncology and cancer genomics publications.

Mutation Types Depicted:
- Normal DNA (baseline)
- Silent Mutation: No amino acid change (e.g., TTA → TTG, Leu → Leu)
- Missense Mutation: Amino acid substitution (e.g., TTA → TCA, Leu → Ser)
- Nonsense Mutation: Premature stop codon (e.g., TTA → TGA, Leu → Stop)
- Frameshift Mutation: Reading frame shift from insertion/deletion

Dependencies: matplotlib, numpy
Output: figures/Figure1_mutation_types.png (300 DPI, publication-ready)

Author: Review Manuscript - Pathogenicity Scoring Algorithms
License: MIT (adapt as needed for your project)
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
from matplotlib.patches import FancyBboxPatch
from pathlib import Path

# Times New Roman for publication consistency
TNR = fm.FontProperties(family='Times New Roman', size=10)
TNR_BOLD = fm.FontProperties(family='Times New Roman', size=10, weight='bold')
TNR_TITLE = fm.FontProperties(family='Times New Roman', size=14, weight='bold')
TNR_LEGEND = fm.FontProperties(family='Times New Roman', size=9)

# Output path: figures/ in repository root
SCRIPT_DIR = Path(__file__).resolve().parent
OUTPUT_PATH = SCRIPT_DIR.parent / "figures" / "Figure1_mutation_types.png"
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)


def create_figure1():
    """Generate the comprehensive mutation analysis diagram."""
    fig, ax = plt.subplots(figsize=(14, 10))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 10)
    ax.axis('off')

    # Title
    ax.text(7, 9.5, 'Types of Point and Frameshift Mutations and Their Effects on Protein Function',
            fontproperties=TNR_TITLE, ha='center', va='center')

    # Section definitions: (y, title, color, content)
    sections = [
        (8.5, 'Normal DNA', '#27AE60',
         'A T G  G C A  A T T  C G A  T T A  T C C  C C A  T A G  G G G\n'
         'Met  Ala  Ile  Arg  Phe  Leu  Pro  Ile  Gly'),
        (6.5, 'Silent Mutation (TTA→TTG)', '#3498DB',
         'Effect: No amino acid change (Leu→Leu)\nChange: TTA to TTG'),
        (5.0, 'Missense Mutation (TTA→TCA)', '#E74C3C',
         'Effect: Leucine → Serine\nChange: TTA to TCA'),
        (3.5, 'Nonsense Mutation (TTA→TGA)', '#9B59B6',
         'Effect: Leucine → Stop codon\nChange: TTA to TGA'),
        (2.0, 'Frameshift Mutation (1 bp deletion)', '#E67E22',
         'Effect: Complete reading frame shift\nChange: 1 bp deletion from TTA to TAC'),
    ]

    for y, title, color, content in sections:
        ax.add_patch(FancyBboxPatch((0.5, y - 0.4), 13, 1.2, boxstyle="round,pad=0.05",
                                    facecolor=color, alpha=0.3, edgecolor=color, linewidth=2))
        ax.text(1, y + 0.2, title, fontproperties=TNR_BOLD, color=color)
        ax.text(1, y - 0.2, content, fontproperties=TNR, fontsize=8, va='top')

    # Legend
    ax.add_patch(FancyBboxPatch((0.5, 0.2), 5, 1.0, boxstyle="round,pad=0.05",
                                facecolor='white', edgecolor='black', linewidth=1))
    ax.text(0.7, 1.0, 'Mutation Types:', fontproperties=TNR_BOLD)
    ax.text(0.8, 0.7, '• Silent: No amino acid change', fontproperties=TNR_LEGEND, color='#3498DB')
    ax.text(0.8, 0.5, '• Missense: Amino acid change', fontproperties=TNR_LEGEND, color='#E74C3C')
    ax.text(0.8, 0.3, '• Nonsense: Stop codon creation', fontproperties=TNR_LEGEND, color='#9B59B6')
    ax.text(0.8, 0.1, '• Frameshift: Reading frame shift', fontproperties=TNR_LEGEND, color='#E67E22')

    plt.tight_layout()
    plt.savefig(OUTPUT_PATH, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f"Saved: {OUTPUT_PATH}")


if __name__ == '__main__':
    create_figure1()
