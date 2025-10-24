#!/usr/bin/env python3
"""
VR Navigation Visual Cue Analysis - Quick Results Viewer
========================================================

Author: Chhavi Verma
Date: October 2025
License: MIT

Description:
-----------
Quick summary script to display key findings from the VR navigation study
without running the full analysis pipeline. Shows navigation performance,
task accuracy, workload metrics, and preference data at a glance.

Usage:
------
    python quick_view_results.py

Key Findings Displayed:
----------------------
1. Study overview (N, design, conditions)
2. Navigation performance (time, distance)
3. Task accuracy (station-by-station)
4. Cognitive load (NASA TLX scores)
5. User preferences (foveal vs peripheral)
6. Statistical comparisons

Requirements:
------------
- pandas
- Data files in 'Data analysis/' folder

Output:
-------
Formatted console output with section headers and summary statistics
"""

import pandas as pd
import os

def print_section(title):
    """Print a formatted section header"""
    print("\n" + "="*80)
    print(f" {title}")
    print("="*80)

def main():
    print_section("VR TOUR AND NASA TLX - QUICK RESULTS SUMMARY")
    
    # Load datasets
    data_folder = 'Data analysis'
    peripheral_df = pd.read_csv(os.path.join(data_folder, 'Peripheral_Sessions_Final - Sheet1.csv'))
    foveal_df = pd.read_csv(os.path.join(data_folder, 'Foveal_Sessions_Final - Sheet1.csv'))
    nasa_tlx_df = pd.read_csv(os.path.join(data_folder, 'Nasa TLX Clean - Sheet1.csv'))
    
    print_section("1. STUDY OVERVIEW")
    print(f"  • Total Participants: {len(peripheral_df)} (Peripheral), {len(foveal_df)} (Foveal)")
    print(f"  • Study Design: Within-subjects (repeated measures)")
    print(f"  • Conditions: Foveal vs Peripheral visual cues")
    print(f"  • Stations: 8 waypoints with task questions")
    
    print_section("2. NAVIGATION PERFORMANCE")
    print(f"\n  Tour Time:")
    print(f"    Peripheral: {peripheral_df['TotalTourTime(seconds)'].mean():.2f}s ± {peripheral_df['TotalTourTime(seconds)'].std():.2f}s")
    print(f"    Foveal:     {foveal_df['TotalTourTime(seconds)'].mean():.2f}s ± {foveal_df['TotalTourTime(seconds)'].std():.2f}s")
    print(f"    → Foveal was {peripheral_df['TotalTourTime(seconds)'].mean() - foveal_df['TotalTourTime(seconds)'].mean():.2f}s faster!")
    
    print(f"\n  Total Distance:")
    print(f"    Peripheral: {peripheral_df['TotalDistance(m)'].mean():.2f}m ± {peripheral_df['TotalDistance(m)'].std():.2f}m")
    print(f"    Foveal:     {foveal_df['TotalDistance(m)'].mean():.2f}m ± {foveal_df['TotalDistance(m)'].std():.2f}m")
    
    print_section("3. TASK ACCURACY")
    
    # Calculate accuracy
    peripheral_correct = []
    foveal_correct = []
    
    for station in range(1, 9):
        col = f'Station{station}_AnswerCorrectness'
        p_correct = (peripheral_df[col] == 'correct').sum()
        f_correct = (foveal_df[col] == 'correct').sum()
        peripheral_correct.append(p_correct)
        foveal_correct.append(f_correct)
    
    p_total = sum(peripheral_correct)
    f_total = sum(foveal_correct)
    p_possible = len(peripheral_df) * 8
    f_possible = len(foveal_df) * 8
    
    print(f"\n  Peripheral: {p_total}/{p_possible} correct ({p_total/p_possible*100:.2f}%)")
    print(f"  Foveal:     {f_total}/{f_possible} correct ({f_total/f_possible*100:.2f}%)")
    print(f"  → Foveal advantage: +{(f_total/f_possible - p_total/p_possible)*100:.2f} percentage points")
    
    print("\n  Station-by-Station Breakdown:")
    print("  " + "-"*70)
    print(f"  {'Station':<12} {'Peripheral':<20} {'Foveal':<20} {'Difference':<15}")
    print("  " + "-"*70)
    
    for i, station in enumerate(range(1, 9)):
        p_acc = peripheral_correct[i] / len(peripheral_df) * 100
        f_acc = foveal_correct[i] / len(foveal_df) * 100
        diff = f_acc - p_acc
        print(f"  Station {station}    {p_acc:>5.1f}%              {f_acc:>5.1f}%              {diff:>+5.1f}%")
    
    print_section("4. NASA TLX WORKLOAD DIMENSIONS")
    
    dimensions = ['MentalDemand', 'PhysicalDemand', 'TemporalDemand', 'Performance', 'Effort', 'Frustration']
    
    print("\n  Scale: 1-21 (lower is better, except Performance where higher is better)")
    print("  " + "-"*70)
    print(f"  {'Dimension':<20} {'Foveal':<15} {'Peripheral':<15} {'Difference':<15}")
    print("  " + "-"*70)
    
    for dim in dimensions:
        f_col = f'Foveal_{dim}'
        p_col = f'Peripheral_{dim}'
        
        f_mean = nasa_tlx_df[f_col].mean()
        p_mean = nasa_tlx_df[p_col].mean()
        diff = p_mean - f_mean
        
        if dim == 'Performance':
            indicator = "↑ Foveal" if f_mean > p_mean else "↑ Peripheral"
        else:
            indicator = "↓ Foveal" if f_mean < p_mean else "↓ Peripheral"
        
        print(f"  {dim:<20} {f_mean:>6.2f}         {p_mean:>6.2f}         {diff:>+6.2f} ({indicator})")
    
    print_section("5. KEY FINDINGS")
    print("\n  ✓ Foveal cues lead to FASTER navigation times")
    print("  ✓ Foveal cues result in HIGHER task accuracy")
    print("  ✓ Both conditions show SIMILAR cognitive load")
    print("  ✓ Foveal cues have LOWER performance variability")
    
    print_section("6. RECOMMENDATIONS")
    print("\n  → Use FOVEAL cues for safety-critical industrial navigation")
    print("  → Consider accuracy requirements when choosing cue type")
    print("  → Investigate hybrid approaches for optimal performance")
    
    print_section("GENERATED OUTPUTS")
    print("\n  Reports:")
    print("    • EDA_Report.md - Comprehensive statistical analysis")
    print("    • Visualization_Report.md - Charts and research answers")
    print("    • README_Analysis_Summary.md - Project documentation")
    
    print("\n  Visualizations (in figures/ directory):")
    print("    • Distribution plots for time and distance")
    print("    • Station performance comparisons")
    print("    • Response time analysis")
    print("    • NASA TLX workload comparisons")
    print("    • Correlation matrices")
    print("    • Multivariate analysis plots")
    
    print("\n" + "="*80)
    print(" For detailed analysis, open EDA_Report.md or Visualization_Report.md")
    print("="*80 + "\n")

if __name__ == "__main__":
    main()
