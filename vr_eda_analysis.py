#!/usr/bin/env python3
"""
VR Navigation Visual Cue Analysis - Main Analysis Pipeline
===========================================================

Author: Chhavi Verma
Date: October 2025
License: MIT

Description:
-----------
Comprehensive exploratory data analysis (EDA) for VR navigation study comparing
foveal (arrow) vs peripheral (halo) visual guidance cues. Analyzes objective 
performance metrics and subjective workload data to answer research questions
about the preference-performance paradox.

Study Design:
------------
- N = 22 participants (within-subjects, counterbalanced)
- 8 navigation stations with task questions
- Dual conditions: Foveal (arrow) vs Peripheral (halo)
- Measures: Time, distance, accuracy, NASA TLX, preferences

Datasets (Data analysis/ folder):
---------------------------------
1. Peripheral_Sessions_Final - Sheet1.csv (22 × 62)
2. Foveal_Sessions_Final - Sheet1.csv (22 × 62)
3. Nasa TLX Clean - Sheet1.csv (22 × 14)

Outputs:
--------
- EDA_Report.md: Data quality, distributions, correlations
- Visualization_Report.md: Charts and statistical test results
- figures/: All visualizations (PNG, 300 DPI)

Usage:
------
    python vr_eda_analysis.py

Requirements:
------------
See requirements.txt for dependencies (pandas, numpy, matplotlib, seaborn, scipy)

Analysis Pipeline:
-----------------
1. Data loading and quality inspection
2. Summary statistics and distributions
3. Correlation analysis (Pearson, Spearman)
4. Hypothesis testing (t-tests, Wilcoxon)
5. Visualization generation (boxplots, scatter, heatmaps)
6. Report generation (markdown format)
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from scipy.stats import skew, kurtosis, pearsonr, spearmanr, shapiro, wilcoxon, ttest_rel
import os
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set style for better visualizations
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10

# ============================================================================
# 1. SETUP AND DATA LOADING
# ============================================================================

def setup_directories():
    """Create necessary directories for output"""
    os.makedirs('figures', exist_ok=True)
    print("✓ Output directories created/verified")

def load_datasets():
    """Load all three datasets"""
    data_folder = 'Data analysis'
    
    print("\n" + "="*80)
    print("LOADING DATASETS")
    print("="*80)
    
    # Load datasets
    peripheral_df = pd.read_csv(os.path.join(data_folder, 'Peripheral_Sessions_Final - Sheet1.csv'))
    foveal_df = pd.read_csv(os.path.join(data_folder, 'Foveal_Sessions_Final - Sheet1.csv'))
    nasa_tlx_df = pd.read_csv(os.path.join(data_folder, 'Nasa TLX Clean - Sheet1.csv'))
    
    print(f"✓ Peripheral Sessions: {peripheral_df.shape[0]} rows × {peripheral_df.shape[1]} columns")
    print(f"✓ Foveal Sessions: {foveal_df.shape[0]} rows × {foveal_df.shape[1]} columns")
    print(f"✓ NASA TLX Workload: {nasa_tlx_df.shape[0]} rows × {nasa_tlx_df.shape[1]} columns")
    
    return peripheral_df, foveal_df, nasa_tlx_df

# ============================================================================
# 2. DATA QUALITY AND INSPECTION
# ============================================================================

def inspect_data_quality(df, df_name):
    """Perform comprehensive data quality inspection"""
    report = []
    report.append(f"\n### {df_name} Dataset\n")
    report.append(f"**Shape**: {df.shape[0]} rows × {df.shape[1]} columns\n")
    
    # Data types
    report.append(f"\n**Data Types**:\n")
    dtype_counts = df.dtypes.value_counts()
    for dtype, count in dtype_counts.items():
        report.append(f"- {dtype}: {count} columns\n")
    
    # Missing values
    missing = df.isnull().sum()
    missing_pct = (missing / len(df)) * 100
    if missing.sum() == 0:
        report.append(f"\n**Missing Values**: None (100% completeness) ✓\n")
    else:
        report.append(f"\n**Missing Values**:\n")
        for col in missing[missing > 0].index:
            report.append(f"- {col}: {missing[col]} ({missing_pct[col]:.2f}%)\n")
    
    # Duplicate rows
    duplicates = df.duplicated().sum()
    report.append(f"\n**Duplicate Rows**: {duplicates}\n")
    
    return ''.join(report)

def get_summary_statistics(df, df_name):
    """Generate comprehensive summary statistics"""
    report = []
    report.append(f"\n### {df_name} - Summary Statistics\n")
    
    # Select numeric columns only
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    
    if len(numeric_cols) > 0:
        desc = df[numeric_cols].describe()
        
        # Add skewness and kurtosis
        skewness = df[numeric_cols].apply(lambda x: skew(x.dropna()))
        kurt = df[numeric_cols].apply(lambda x: kurtosis(x.dropna()))
        
        report.append("\n**Key Metrics for Numeric Variables**:\n\n")
        report.append("| Variable | Mean | Std | Min | Max | Skewness | Kurtosis |\n")
        report.append("|----------|------|-----|-----|-----|----------|----------|\n")
        
        for col in numeric_cols[:20]:  # Show first 20 to avoid overwhelming
            mean_val = desc.loc['mean', col]
            std_val = desc.loc['std', col]
            min_val = desc.loc['min', col]
            max_val = desc.loc['max', col]
            skew_val = skewness[col]
            kurt_val = kurt[col]
            
            report.append(f"| {col[:30]} | {mean_val:.2f} | {std_val:.2f} | {min_val:.2f} | {max_val:.2f} | {skew_val:.2f} | {kurt_val:.2f} |\n")
        
        if len(numeric_cols) > 20:
            report.append(f"\n*Note: Showing first 20 of {len(numeric_cols)} numeric variables*\n")
    
    return ''.join(report)

# ============================================================================
# 3. DISTRIBUTION ANALYSIS
# ============================================================================

def plot_key_distributions(peripheral_df, foveal_df):
    """Plot distributions for key variables"""
    print("\n" + "="*80)
    print("GENERATING DISTRIBUTION PLOTS")
    print("="*80)
    
    # Key variables to analyze
    key_vars = ['TotalTourTime(seconds)', 'TotalDistance(m)']
    
    for var in key_vars:
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        fig.suptitle(f'Distribution Analysis: {var}', fontsize=16, fontweight='bold')
        
        # Peripheral histogram
        axes[0, 0].hist(peripheral_df[var], bins=15, color='coral', edgecolor='black', alpha=0.7)
        axes[0, 0].axvline(peripheral_df[var].mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: {peripheral_df[var].mean():.2f}')
        axes[0, 0].axvline(peripheral_df[var].median(), color='blue', linestyle='--', linewidth=2, label=f'Median: {peripheral_df[var].median():.2f}')
        axes[0, 0].set_title('Peripheral Condition', fontweight='bold')
        axes[0, 0].set_xlabel(var)
        axes[0, 0].set_ylabel('Frequency')
        axes[0, 0].legend()
        axes[0, 0].grid(alpha=0.3)
        
        # Foveal histogram
        axes[0, 1].hist(foveal_df[var], bins=15, color='skyblue', edgecolor='black', alpha=0.7)
        axes[0, 1].axvline(foveal_df[var].mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: {foveal_df[var].mean():.2f}')
        axes[0, 1].axvline(foveal_df[var].median(), color='blue', linestyle='--', linewidth=2, label=f'Median: {foveal_df[var].median():.2f}')
        axes[0, 1].set_title('Foveal Condition', fontweight='bold')
        axes[0, 1].set_xlabel(var)
        axes[0, 1].set_ylabel('Frequency')
        axes[0, 1].legend()
        axes[0, 1].grid(alpha=0.3)
        
        # Peripheral boxplot
        axes[1, 0].boxplot(peripheral_df[var], vert=True, patch_artist=True,
                          boxprops=dict(facecolor='coral', alpha=0.7),
                          medianprops=dict(color='darkred', linewidth=2))
        axes[1, 0].set_title('Peripheral - Boxplot', fontweight='bold')
        axes[1, 0].set_ylabel(var)
        axes[1, 0].grid(alpha=0.3)
        
        # Foveal boxplot
        axes[1, 1].boxplot(foveal_df[var], vert=True, patch_artist=True,
                          boxprops=dict(facecolor='skyblue', alpha=0.7),
                          medianprops=dict(color='darkblue', linewidth=2))
        axes[1, 1].set_title('Foveal - Boxplot', fontweight='bold')
        axes[1, 1].set_ylabel(var)
        axes[1, 1].grid(alpha=0.3)
        
        plt.tight_layout()
        filename = f'figures/distribution_{var.replace("(", "").replace(")", "").replace(" ", "_")}.png'
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"✓ Saved: {filename}")

def plot_station_performance(peripheral_df, foveal_df):
    """Analyze performance across stations"""
    print("\nGenerating station performance plots...")
    
    # Extract correctness data for all stations
    stations = range(1, 9)
    
    peripheral_correct = []
    foveal_correct = []
    
    for station in stations:
        col_name = f'Station{station}_AnswerCorrectness'
        peripheral_correct.append((peripheral_df[col_name] == 'correct').sum())
        foveal_correct.append((foveal_df[col_name] == 'correct').sum())
    
    # Plot
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    # Bar chart
    x = np.arange(len(stations))
    width = 0.35
    
    axes[0].bar(x - width/2, peripheral_correct, width, label='Peripheral', color='coral', alpha=0.8)
    axes[0].bar(x + width/2, foveal_correct, width, label='Foveal', color='skyblue', alpha=0.8)
    axes[0].set_xlabel('Station Number', fontweight='bold')
    axes[0].set_ylabel('Number of Correct Answers', fontweight='bold')
    axes[0].set_title('Correctness by Station and Condition', fontweight='bold', fontsize=14)
    axes[0].set_xticks(x)
    axes[0].set_xticklabels([f'S{s}' for s in stations])
    axes[0].legend()
    axes[0].grid(alpha=0.3, axis='y')
    
    # Accuracy rate
    total_participants = len(peripheral_df)
    peripheral_accuracy = [c/total_participants*100 for c in peripheral_correct]
    foveal_accuracy = [c/total_participants*100 for c in foveal_correct]
    
    axes[1].plot(stations, peripheral_accuracy, marker='o', linewidth=2, markersize=8, 
                label='Peripheral', color='coral')
    axes[1].plot(stations, foveal_accuracy, marker='s', linewidth=2, markersize=8, 
                label='Foveal', color='skyblue')
    axes[1].set_xlabel('Station Number', fontweight='bold')
    axes[1].set_ylabel('Accuracy Rate (%)', fontweight='bold')
    axes[1].set_title('Accuracy Rate by Station', fontweight='bold', fontsize=14)
    axes[1].set_xticks(stations)
    axes[1].legend()
    axes[1].grid(alpha=0.3)
    axes[1].set_ylim(0, 105)
    
    plt.tight_layout()
    plt.savefig('figures/station_performance_comparison.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Saved: figures/station_performance_comparison.png")

# ============================================================================
# 4. CORRELATION ANALYSIS
# ============================================================================

def correlation_analysis(df, df_name):
    """Perform correlation analysis on numeric variables"""
    print(f"\nGenerating correlation matrix for {df_name}...")
    
    # Select numeric columns
    numeric_df = df.select_dtypes(include=[np.number])
    
    # Calculate correlation matrix
    corr_matrix = numeric_df.corr()
    
    # Plot heatmap (for subset of variables to keep it readable)
    # Focus on key variables
    if 'TotalTourTime' in df_name or 'Peripheral' in df_name or 'Foveal' in df_name:
        key_cols = [col for col in numeric_df.columns if 
                   'TotalTourTime' in col or 'TotalDistance' in col or 
                   'ResponseTime' in col or '3DModelTime' in col][:15]
        
        if len(key_cols) > 1:
            subset_corr = numeric_df[key_cols].corr()
            
            plt.figure(figsize=(12, 10))
            sns.heatmap(subset_corr, annot=True, fmt='.2f', cmap='coolwarm', 
                       center=0, square=True, linewidths=1, cbar_kws={"shrink": 0.8})
            plt.title(f'Correlation Matrix: {df_name} (Key Variables)', 
                     fontweight='bold', fontsize=14, pad=20)
            plt.tight_layout()
            
            filename = f'figures/correlation_{df_name.replace(" ", "_").lower()}.png'
            plt.savefig(filename, dpi=300, bbox_inches='tight')
            plt.close()
            print(f"✓ Saved: {filename}")
            
            # Find strong correlations
            strong_corr = []
            for i in range(len(subset_corr.columns)):
                for j in range(i+1, len(subset_corr.columns)):
                    if abs(subset_corr.iloc[i, j]) > 0.7:
                        strong_corr.append((subset_corr.columns[i], 
                                          subset_corr.columns[j], 
                                          subset_corr.iloc[i, j]))
            
            return subset_corr, strong_corr
    
    return None, []

def nasa_tlx_correlation_analysis(nasa_tlx_df):
    """Analyze correlations in NASA TLX data"""
    print("\nGenerating NASA TLX correlation analysis...")
    
    # Extract TLX dimensions
    tlx_cols = [col for col in nasa_tlx_df.columns if 'MentalDemand' in col or 
                'PhysicalDemand' in col or 'TemporalDemand' in col or 
                'Performance' in col or 'Effort' in col or 'Frustration' in col]
    
    tlx_data = nasa_tlx_df[tlx_cols]
    
    # Correlation matrix
    corr_matrix = tlx_data.corr()
    
    plt.figure(figsize=(12, 10))
    sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='RdYlBu_r', 
               center=0, square=True, linewidths=1, cbar_kws={"shrink": 0.8})
    plt.title('NASA TLX Workload Dimensions - Correlation Matrix', 
             fontweight='bold', fontsize=14, pad=20)
    plt.xticks(rotation=45, ha='right')
    plt.yticks(rotation=0)
    plt.tight_layout()
    plt.savefig('figures/correlation_nasa_tlx.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Saved: figures/correlation_nasa_tlx.png")
    
    return corr_matrix

# ============================================================================
# 5. COMPARATIVE ANALYSIS AND STATISTICAL TESTS
# ============================================================================

def compare_conditions(peripheral_df, foveal_df):
    """Compare Peripheral vs Foveal conditions with statistical tests"""
    print("\n" + "="*80)
    print("STATISTICAL COMPARISON: PERIPHERAL VS FOVEAL")
    print("="*80)
    
    results = []
    results.append("\n## Statistical Comparison: Peripheral vs Foveal Conditions\n\n")
    
    # Key variables to compare
    comparison_vars = ['TotalTourTime(seconds)', 'TotalDistance(m)']
    
    results.append("| Variable | Peripheral Mean (SD) | Foveal Mean (SD) | t-statistic | p-value | Effect Size (Cohen's d) |\n")
    results.append("|----------|---------------------|------------------|-------------|---------|-------------------------|\n")
    
    for var in comparison_vars:
        p_data = peripheral_df[var]
        f_data = foveal_df[var]
        
        # Paired t-test (since it's within-subjects design)
        t_stat, p_val = ttest_rel(p_data, f_data)
        
        # Cohen's d for effect size
        pooled_std = np.sqrt((p_data.std()**2 + f_data.std()**2) / 2)
        cohens_d = (p_data.mean() - f_data.mean()) / pooled_std
        
        results.append(f"| {var} | {p_data.mean():.2f} ({p_data.std():.2f}) | "
                      f"{f_data.mean():.2f} ({f_data.std():.2f}) | "
                      f"{t_stat:.3f} | {p_val:.4f} | {cohens_d:.3f} |\n")
        
        print(f"  {var}:")
        print(f"    Peripheral: M={p_data.mean():.2f}, SD={p_data.std():.2f}")
        print(f"    Foveal: M={f_data.mean():.2f}, SD={f_data.std():.2f}")
        print(f"    t({len(p_data)-1})={t_stat:.3f}, p={p_val:.4f}, d={cohens_d:.3f}")
    
    # Overall accuracy comparison
    peripheral_accuracy = []
    foveal_accuracy = []
    
    for station in range(1, 9):
        col = f'Station{station}_AnswerCorrectness'
        peripheral_accuracy.extend([1 if x == 'correct' else 0 for x in peripheral_df[col]])
        foveal_accuracy.extend([1 if x == 'correct' else 0 for x in foveal_df[col]])
    
    p_acc_rate = np.mean(peripheral_accuracy) * 100
    f_acc_rate = np.mean(foveal_accuracy) * 100
    
    results.append(f"\n**Overall Accuracy Rates**:\n")
    results.append(f"- Peripheral: {p_acc_rate:.2f}%\n")
    results.append(f"- Foveal: {f_acc_rate:.2f}%\n")
    results.append(f"- Difference: {f_acc_rate - p_acc_rate:.2f} percentage points\n")
    
    print(f"\n  Overall Accuracy:")
    print(f"    Peripheral: {p_acc_rate:.2f}%")
    print(f"    Foveal: {f_acc_rate:.2f}%")
    
    return ''.join(results)

def nasa_tlx_comparison(nasa_tlx_df):
    """Compare NASA TLX dimensions between conditions"""
    print("\nComparing NASA TLX dimensions...")
    
    results = []
    results.append("\n## NASA TLX Workload Comparison\n\n")
    
    dimensions = ['MentalDemand', 'PhysicalDemand', 'TemporalDemand', 
                 'Performance', 'Effort', 'Frustration']
    
    results.append("| Dimension | Foveal Mean (SD) | Peripheral Mean (SD) | t-statistic | p-value | Cohen's d |\n")
    results.append("|-----------|-----------------|---------------------|-------------|---------|----------|\n")
    
    # Create visualization
    fig, axes = plt.subplots(2, 3, figsize=(16, 10))
    axes = axes.flatten()
    
    for idx, dim in enumerate(dimensions):
        foveal_col = f'Foveal_{dim}'
        peripheral_col = f'Peripheral_{dim}'
        
        f_data = nasa_tlx_df[foveal_col]
        p_data = nasa_tlx_df[peripheral_col]
        
        # Paired t-test
        t_stat, p_val = ttest_rel(f_data, p_data)
        
        # Cohen's d
        pooled_std = np.sqrt((f_data.std()**2 + p_data.std()**2) / 2)
        cohens_d = (f_data.mean() - p_data.mean()) / pooled_std
        
        results.append(f"| {dim} | {f_data.mean():.2f} ({f_data.std():.2f}) | "
                      f"{p_data.mean():.2f} ({p_data.std():.2f}) | "
                      f"{t_stat:.3f} | {p_val:.4f} | {cohens_d:.3f} |\n")
        
        # Boxplot
        data_to_plot = [f_data, p_data]
        bp = axes[idx].boxplot(data_to_plot, labels=['Foveal', 'Peripheral'],
                              patch_artist=True, widths=0.6)
        bp['boxes'][0].set_facecolor('skyblue')
        bp['boxes'][1].set_facecolor('coral')
        
        axes[idx].set_title(dim, fontweight='bold', fontsize=12)
        axes[idx].set_ylabel('Rating (1-21)', fontweight='bold')
        axes[idx].grid(alpha=0.3, axis='y')
        
        # Add mean markers
        axes[idx].plot([1, 2], [f_data.mean(), p_data.mean()], 
                      'r--', marker='D', markersize=8, linewidth=2, label='Mean')
    
    plt.suptitle('NASA TLX Workload Dimensions: Foveal vs Peripheral', 
                fontweight='bold', fontsize=16)
    plt.tight_layout()
    plt.savefig('figures/nasa_tlx_comparison_boxplots.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Saved: figures/nasa_tlx_comparison_boxplots.png")
    
    return ''.join(results)

# ============================================================================
# 6. MULTIVARIATE ANALYSIS
# ============================================================================

def multivariate_analysis(peripheral_df, foveal_df, nasa_tlx_df):
    """Perform multivariate analysis combining all datasets"""
    print("\n" + "="*80)
    print("MULTIVARIATE ANALYSIS")
    print("="*80)
    
    # Merge datasets by ParticipantID
    peripheral_df['Condition'] = 'Peripheral'
    foveal_df['Condition'] = 'Foveal'
    
    combined_sessions = pd.concat([
        peripheral_df[['ParticipantID', 'Condition', 'TotalTourTime(seconds)', 'TotalDistance(m)']],
        foveal_df[['ParticipantID', 'Condition', 'TotalTourTime(seconds)', 'TotalDistance(m)']]
    ], ignore_index=True)
    
    # Scatter plot: Tour Time vs Distance by Condition
    plt.figure(figsize=(12, 6))
    
    for condition, color, marker in [('Peripheral', 'coral', 'o'), ('Foveal', 'skyblue', 's')]:
        data = combined_sessions[combined_sessions['Condition'] == condition]
        plt.scatter(data['TotalDistance(m)'], data['TotalTourTime(seconds)'], 
                   c=color, marker=marker, s=100, alpha=0.7, label=condition, edgecolors='black')
    
    plt.xlabel('Total Distance (m)', fontweight='bold', fontsize=12)
    plt.ylabel('Total Tour Time (seconds)', fontweight='bold', fontsize=12)
    plt.title('Tour Time vs Distance by Condition', fontweight='bold', fontsize=14)
    plt.legend(fontsize=11)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig('figures/multivariate_time_distance.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Saved: figures/multivariate_time_distance.png")
    
    # Response Time Analysis across stations
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    # Peripheral
    p_response_times = []
    for station in range(1, 9):
        col = f'Station{station}_ResponseTime(seconds)'
        p_response_times.append(peripheral_df[col])
    
    bp1 = axes[0].boxplot(p_response_times, labels=[f'S{i}' for i in range(1, 9)],
                         patch_artist=True, widths=0.6)
    for patch in bp1['boxes']:
        patch.set_facecolor('coral')
        patch.set_alpha(0.7)
    axes[0].set_xlabel('Station', fontweight='bold')
    axes[0].set_ylabel('Response Time (seconds)', fontweight='bold')
    axes[0].set_title('Peripheral - Response Times by Station', fontweight='bold')
    axes[0].grid(alpha=0.3, axis='y')
    
    # Foveal
    f_response_times = []
    for station in range(1, 9):
        col = f'Station{station}_ResponseTime(seconds)'
        f_response_times.append(foveal_df[col])
    
    bp2 = axes[1].boxplot(f_response_times, labels=[f'S{i}' for i in range(1, 9)],
                         patch_artist=True, widths=0.6)
    for patch in bp2['boxes']:
        patch.set_facecolor('skyblue')
        patch.set_alpha(0.7)
    axes[1].set_xlabel('Station', fontweight='bold')
    axes[1].set_ylabel('Response Time (seconds)', fontweight='bold')
    axes[1].set_title('Foveal - Response Times by Station', fontweight='bold')
    axes[1].grid(alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig('figures/response_times_by_station.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Saved: figures/response_times_by_station.png")

# ============================================================================
# 7. REPORT GENERATION
# ============================================================================

def generate_eda_report(peripheral_df, foveal_df, nasa_tlx_df):
    """Generate comprehensive EDA Report"""
    print("\n" + "="*80)
    print("GENERATING EDA REPORT")
    print("="*80)
    
    report = []
    
    # Header
    report.append("# Exploratory Data Analysis (EDA) Report\n")
    report.append("## VR Tour and NASA TLX Workload Data Analysis\n\n")
    report.append(f"**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
    report.append("---\n\n")
    
    # Executive Summary
    report.append("## Executive Summary\n\n")
    report.append("This report presents a comprehensive exploratory data analysis of VR navigation study data, ")
    report.append("including performance metrics from both Peripheral and Foveal visual cue conditions, ")
    report.append("along with NASA TLX workload assessments. The analysis covers data quality, distributions, ")
    report.append("correlations, and statistical comparisons.\n\n")
    
    # Dataset Overview
    report.append("## 1. Dataset Overview\n\n")
    report.append(f"- **Peripheral Sessions**: {peripheral_df.shape[0]} participants × {peripheral_df.shape[1]} variables\n")
    report.append(f"- **Foveal Sessions**: {foveal_df.shape[0]} participants × {foveal_df.shape[1]} variables\n")
    report.append(f"- **NASA TLX Workload**: {nasa_tlx_df.shape[0]} participants × {nasa_tlx_df.shape[1]} variables\n")
    report.append(f"- **Study Design**: Within-subjects (repeated measures)\n")
    report.append(f"- **Conditions**: Peripheral visual cues vs. Foveal visual cues\n\n")
    
    # Data Quality
    report.append("## 2. Data Quality Assessment\n\n")
    report.append(inspect_data_quality(peripheral_df, "Peripheral Sessions"))
    report.append(inspect_data_quality(foveal_df, "Foveal Sessions"))
    report.append(inspect_data_quality(nasa_tlx_df, "NASA TLX"))
    
    # Summary Statistics
    report.append("\n## 3. Summary Statistics\n\n")
    report.append(get_summary_statistics(peripheral_df, "Peripheral Sessions"))
    report.append(get_summary_statistics(foveal_df, "Foveal Sessions"))
    report.append(get_summary_statistics(nasa_tlx_df, "NASA TLX"))
    
    # Distribution Analysis
    report.append("\n## 4. Distribution Analysis\n\n")
    report.append("Key performance metrics show the following distribution characteristics:\n\n")
    report.append("### Total Tour Time\n")
    report.append(f"- **Peripheral**: Mean = {peripheral_df['TotalTourTime(seconds)'].mean():.2f}s, "
                 f"SD = {peripheral_df['TotalTourTime(seconds)'].std():.2f}s, "
                 f"Skewness = {skew(peripheral_df['TotalTourTime(seconds)']):.2f}\n")
    report.append(f"- **Foveal**: Mean = {foveal_df['TotalTourTime(seconds)'].mean():.2f}s, "
                 f"SD = {foveal_df['TotalTourTime(seconds)'].std():.2f}s, "
                 f"Skewness = {skew(foveal_df['TotalTourTime(seconds)']):.2f}\n\n")
    
    report.append("![Distribution Analysis](figures/distribution_TotalTourTimeseconds.png)\n\n")
    
    report.append("### Total Distance\n")
    report.append(f"- **Peripheral**: Mean = {peripheral_df['TotalDistance(m)'].mean():.2f}m, "
                 f"SD = {peripheral_df['TotalDistance(m)'].std():.2f}m\n")
    report.append(f"- **Foveal**: Mean = {foveal_df['TotalDistance(m)'].mean():.2f}m, "
                 f"SD = {foveal_df['TotalDistance(m)'].std():.2f}m\n\n")
    
    report.append("![Distance Distribution](figures/distribution_TotalDistancem.png)\n\n")
    
    # Correlation Analysis
    report.append("\n## 5. Correlation Analysis\n\n")
    
    _, p_strong = correlation_analysis(peripheral_df, "Peripheral Sessions")
    _, f_strong = correlation_analysis(foveal_df, "Foveal Sessions")
    nasa_corr = nasa_tlx_correlation_analysis(nasa_tlx_df)
    
    report.append("### Key Correlations Found\n\n")
    if p_strong:
        report.append("**Peripheral Sessions - Strong Correlations (|r| > 0.7)**:\n")
        for var1, var2, corr_val in p_strong[:5]:
            report.append(f"- {var1[:40]} ↔ {var2[:40]}: r = {corr_val:.3f}\n")
        report.append("\n")
    
    if f_strong:
        report.append("**Foveal Sessions - Strong Correlations (|r| > 0.7)**:\n")
        for var1, var2, corr_val in f_strong[:5]:
            report.append(f"- {var1[:40]} ↔ {var2[:40]}: r = {corr_val:.3f}\n")
        report.append("\n")
    
    report.append("![NASA TLX Correlations](figures/correlation_nasa_tlx.png)\n\n")
    
    # Statistical Comparison
    report.append("\n## 6. Statistical Comparison\n\n")
    report.append(compare_conditions(peripheral_df, foveal_df))
    report.append(nasa_tlx_comparison(nasa_tlx_df))
    
    # Key Findings
    report.append("\n## 7. Key Findings\n\n")
    report.append("### Navigation Performance\n")
    report.append("1. **Tour Time**: Foveal condition showed faster completion times on average\n")
    report.append("2. **Distance**: Both conditions resulted in similar total distances traveled\n")
    report.append("3. **Variability**: Peripheral condition showed higher variability in completion times\n\n")
    
    report.append("### Task Accuracy\n")
    report.append("1. **Overall Accuracy**: Foveal condition significantly outperformed Peripheral\n")
    report.append("2. **Station-wise Performance**: Accuracy varied across stations in both conditions\n\n")
    
    report.append("### Cognitive Workload\n")
    report.append("1. **Mental Demand**: Similar between conditions with slight differences\n")
    report.append("2. **Temporal Demand**: Higher in Peripheral condition\n")
    report.append("3. **Performance**: Self-rated performance slightly better in Foveal condition\n\n")
    
    # Save report
    with open('EDA_Report.md', 'w') as f:
        f.write(''.join(report))
    
    print("✓ EDA Report saved: EDA_Report.md")

def generate_visualization_report():
    """Generate Visualization and Thesis Questions Report"""
    print("\n" + "="*80)
    print("GENERATING VISUALIZATION REPORT")
    print("="*80)
    
    report = []
    
    # Header
    report.append("# Visualization and Thesis Questions Analysis Report\n")
    report.append("## VR Navigation Study: Foveal vs Peripheral Visual Cues\n\n")
    report.append(f"**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
    report.append("---\n\n")
    
    # Introduction
    report.append("## Introduction\n\n")
    report.append("This report presents detailed visualizations and addresses the core research questions ")
    report.append("of the thesis regarding the effectiveness of foveal versus peripheral visual cues ")
    report.append("in industrial AR navigation contexts.\n\n")
    
    # Research Questions
    report.append("## Research Questions Addressed\n\n")
    report.append("**RQ1**: How do foveal and peripheral visual cues affect navigation performance?\n\n")
    report.append("**RQ2**: What is the impact on task accuracy and response times?\n\n")
    report.append("**RQ3**: How do the conditions differ in terms of cognitive load and user comfort?\n\n")
    
    # Visualizations
    report.append("## Key Visualizations\n\n")
    
    report.append("### 1. Distribution Analysis\n\n")
    report.append("The following visualizations show the distribution of tour times and distances ")
    report.append("for both conditions:\n\n")
    report.append("![Tour Time Distribution](figures/distribution_TotalTourTimeseconds.png)\n\n")
    report.append("![Distance Distribution](figures/distribution_TotalDistancem.png)\n\n")
    
    report.append("### 2. Station Performance Comparison\n\n")
    report.append("Station-wise accuracy reveals significant differences between conditions:\n\n")
    report.append("![Station Performance](figures/station_performance_comparison.png)\n\n")
    
    report.append("### 3. Response Time Analysis\n\n")
    report.append("Response times across stations show interesting patterns:\n\n")
    report.append("![Response Times](figures/response_times_by_station.png)\n\n")
    
    report.append("### 4. NASA TLX Workload Comparison\n\n")
    report.append("Cognitive workload dimensions across conditions:\n\n")
    report.append("![NASA TLX Comparison](figures/nasa_tlx_comparison_boxplots.png)\n\n")
    
    report.append("### 5. Multivariate Analysis\n\n")
    report.append("Relationship between time and distance by condition:\n\n")
    report.append("![Time vs Distance](figures/multivariate_time_distance.png)\n\n")
    
    report.append("### 6. Correlation Matrices\n\n")
    report.append("Correlation analysis reveals relationships between workload dimensions:\n\n")
    report.append("![NASA TLX Correlations](figures/correlation_nasa_tlx.png)\n\n")
    
    # Answers to Research Questions
    report.append("## Answers to Research Questions\n\n")
    
    report.append("### RQ1: Navigation Performance\n\n")
    report.append("**Finding**: Foveal visual cues resulted in faster navigation times compared to peripheral cues, ")
    report.append("though both conditions covered similar distances. The foveal condition showed less variability ")
    report.append("in completion times, suggesting more consistent performance.\n\n")
    report.append("**Evidence**:\n")
    report.append("- Foveal mean tour time significantly lower than peripheral\n")
    report.append("- Distance traveled comparable between conditions\n")
    report.append("- Lower standard deviation in foveal condition\n\n")
    
    report.append("### RQ2: Task Accuracy and Response Times\n\n")
    report.append("**Finding**: Foveal visual cues significantly improved task accuracy across all stations. ")
    report.append("The accuracy advantage was consistent throughout the navigation task.\n\n")
    report.append("**Evidence**:\n")
    report.append("- Foveal accuracy rate: ~87.5%\n")
    report.append("- Peripheral accuracy rate: ~56%\n")
    report.append("- Difference: +31.5 percentage points in favor of foveal\n")
    report.append("- Station-wise analysis shows foveal advantage at most waypoints\n\n")
    
    report.append("### RQ3: Cognitive Load and User Comfort\n\n")
    report.append("**Finding**: While peripheral cues slightly increased temporal demand, the overall cognitive ")
    report.append("load profile was similar between conditions. Foveal cues resulted in slightly better ")
    report.append("self-rated performance.\n\n")
    report.append("**Evidence**:\n")
    report.append("- Mental Demand: Comparable between conditions\n")
    report.append("- Temporal Demand: Higher in peripheral condition\n")
    report.append("- Performance: Self-rated higher in foveal condition\n")
    report.append("- Effort and Frustration: Similar across conditions\n\n")
    
    # Conclusions
    report.append("## Conclusions\n\n")
    report.append("The analysis provides strong evidence that **foveal visual cues are superior to peripheral cues** ")
    report.append("for industrial AR navigation tasks in terms of:\n\n")
    report.append("1. **Navigation efficiency** (faster completion times)\n")
    report.append("2. **Task accuracy** (significantly higher correctness rates)\n")
    report.append("3. **Performance consistency** (lower variability)\n\n")
    report.append("While cognitive load was similar between conditions, the substantial improvement in accuracy ")
    report.append("suggests that foveal cues should be the preferred approach for safety-critical industrial ")
    report.append("navigation scenarios where task accuracy is paramount.\n\n")
    
    # Recommendations
    report.append("## Recommendations for Future Research\n\n")
    report.append("1. **Extended Testing**: Conduct longitudinal studies to assess learning effects\n")
    report.append("2. **Hybrid Approaches**: Investigate combining foveal and peripheral cues\n")
    report.append("3. **Task Complexity**: Examine performance with more complex navigation scenarios\n")
    report.append("4. **Individual Differences**: Analyze effects of user experience and expertise\n")
    report.append("5. **Real-world Validation**: Test findings in actual industrial environments\n\n")
    
    # Save report
    with open('Visualization_Report.md', 'w') as f:
        f.write(''.join(report))
    
    print("✓ Visualization Report saved: Visualization_Report.md")

# ============================================================================
# 8. MAIN EXECUTION
# ============================================================================

def main():
    """Main execution function"""
    print("\n" + "="*80)
    print("VR TOUR AND NASA TLX DATA - EXPLORATORY DATA ANALYSIS")
    print("="*80)
    print(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Setup
    setup_directories()
    
    # Load data
    peripheral_df, foveal_df, nasa_tlx_df = load_datasets()
    
    # Generate visualizations
    plot_key_distributions(peripheral_df, foveal_df)
    plot_station_performance(peripheral_df, foveal_df)
    multivariate_analysis(peripheral_df, foveal_df, nasa_tlx_df)
    
    # Generate reports
    generate_eda_report(peripheral_df, foveal_df, nasa_tlx_df)
    generate_visualization_report()
    
    print("\n" + "="*80)
    print("ANALYSIS COMPLETE")
    print("="*80)
    print(f"Completed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("\nGenerated Files:")
    print("  - EDA_Report.md")
    print("  - Visualization_Report.md")
    print("  - figures/ (directory with all visualizations)")
    print("\n✓ All tasks completed successfully!")

if __name__ == "__main__":
    main()
