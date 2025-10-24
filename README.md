# VR Navigation Visual Cue Analysis

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Comprehensive analysis of visual guidance systems in industrial VR environments, examining the preference-performance dissociation between foveal (arrow) and peripheral (halo) cues.

## 📊 Study Overview

This repository contains the complete data analysis pipeline for a within-subjects study investigating how visual cue placement affects navigation performance and user experience in industrial VR tours.

**Key Findings:**
- **Preference-Performance Paradox**: 27% faster navigation with foveal cues, but only 54.5% user preference (nearly 50/50 split)
- **Statistical Significance**: d = 0.88 for time (p < 0.001), d = 0.60 for distance (p = 0.016)
- **Cognitive Load**: No significant difference in NASA TLX scores between conditions
- **Task Accuracy**: Task complexity matters more than cue type (p < 0.001)

**Study Design:**
- N = 22 participants
- Within-subjects counterbalanced design
- 8 navigation stations with task questions
- Dual data collection: objective performance + subjective workload

## 🗂️ Repository Structure

```
Contra/
├── Data analysis/              # Raw and processed datasets
│   ├── Foveal_Sessions_Final - Sheet1.csv
│   ├── Peripheral_Sessions_Final - Sheet1.csv
│   ├── Nasa TLX Clean - Sheet1.csv
│   ├── Survey_Data_Cleaned.csv
│   └── Sentiment_Analysis.csv
├── figures/                    # Generated visualizations
│   ├── milestone2/            # Subjective analysis charts (16 figures)
│   ├── milestone3/            # Integration synthesis charts (12 figures)
│   └── *.png                  # Core EDA visualizations
├── vr_eda_analysis.py         # Main analysis pipeline (792 lines)
├── quick_view_results.py      # Quick summary script (129 lines)
├── VR_EDA_Interactive.ipynb   # Jupyter notebook for exploration
├── MILESTONE_1_SUBMISSION.md  # Objective performance analysis
├── MILESTONE_2_SUBMISSION.md  # Subjective experience analysis
├── MILESTONE_3_SUBMISSION.md  # Integrated research synthesis (1030 lines)
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/vr-navigation-analysis.git
cd vr-navigation-analysis
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

### Usage

#### Option 1: Quick Results View
See key findings instantly without running full analysis:
```bash
python quick_view_results.py
```

#### Option 2: Full Analysis Pipeline
Run comprehensive EDA and generate all reports:
```bash
python vr_eda_analysis.py
```

This generates:
- `EDA_Report.md` - Detailed data exploration
- `Visualization_Report.md` - Charts and statistical tests
- `figures/` - All visualizations (PNG format, 300 DPI)

#### Option 3: Interactive Exploration
Launch Jupyter notebook for hands-on analysis:
```bash
jupyter notebook VR_EDA_Interactive.ipynb
```

## 📈 Key Analyses

### 1. Navigation Performance (RQ1)
- **Time**: Paired t-test comparing tour completion times
- **Distance**: Paired t-test comparing path lengths
- **Effect sizes**: Cohen's d with 95% confidence intervals

### 2. Task Accuracy (RQ2)
- **Station-by-station**: Chi-square tests for correctness
- **Complexity analysis**: Task difficulty categorization
- **Response time**: Wilcoxon signed-rank tests

### 3. Cognitive Load (RQ3)
- **NASA TLX**: 6-dimension workload assessment
- **Likert scales**: 5-dimension subjective ratings
- **Integration**: Multi-metric comparison

### 4. Preference-Performance Paradox
- **Hypothesis testing**: H1-H4 validation
- **Multifactorial model**: 6 preference factors
- **Theoretical framework**: Context-adaptive design implications

## 📊 Visualizations

The analysis generates 28+ high-resolution figures:

**Milestone 2 (Subjective Analysis)**: 16 figures
- NASA TLX comparisons, Likert scale distributions
- Preference breakdowns, sentiment analysis
- Free-text response coding

**Milestone 3 (Integration Synthesis)**: 12 figures
- Executive summary (6-panel comparison)
- Paradox visualization (performance vs preference)
- Station accuracy with significance markers
- Hypothesis results summary
- Effect size interpretations
- Multi-factorial preference model
- Research question summary matrix
- Analysis pipeline flowchart

## 🔬 Statistical Methods

- **Parametric tests**: Paired t-tests for normally distributed metrics
- **Non-parametric tests**: Wilcoxon signed-rank for skewed distributions
- **Effect sizes**: Cohen's d (range: 0.45-2.13 across measures)
- **Confidence intervals**: 95% CIs for all primary outcomes
- **Correlation analysis**: Pearson and Spearman correlations
- **Power analysis**: Retrospective power calculations

## 📝 Research Questions

**RQ1**: How do foveal vs peripheral cues affect navigation performance?
- ✅ **Foveal significantly faster**: 27% time reduction (p < 0.001)
- ✅ **Shorter distances**: 2.18m reduction (p = 0.016)

**RQ2**: How do cues affect task accuracy at stations?
- ❌ **No significant difference** in overall accuracy (p = 0.317)
- ✅ **Task complexity matters**: Simple tasks easier than complex (p < 0.001)

**RQ3**: How do cues affect cognitive load and experience?
- ❌ **No significant workload difference** (NASA TLX: p = 0.168-0.938)
- ⚠️ **Preference paradox**: 54.5% prefer foveal despite clear advantage

## 🎯 Key Insights

1. **Performance-Preference Dissociation**: Users don't prefer what helps them most
2. **Multifactorial Preferences**: 6 factors influence choice (not just performance)
3. **Context-Adaptive Design**: Different cues may suit different tasks/users
4. **Subjective Perception Mismatch**: Users feel equal workload despite performance gaps

## 🛠️ Technical Details

**Languages**: Python 3.8+

**Core Libraries**:
- `pandas` (1.5.0+) - Data manipulation
- `numpy` (1.23.0+) - Numerical computing
- `matplotlib` (3.6.0+) - Visualization
- `seaborn` (0.12.0+) - Statistical plotting
- `scipy` (1.9.0+) - Statistical tests
- `statsmodels` (0.14.0+) - Advanced statistics

**Code Quality**:
- Modular function design
- Comprehensive docstrings
- Error handling and validation
- Reproducible random seeds

## 📄 Citation

If you use this analysis in your research, please cite:

```bibtex
@misc{vr_navigation_2025,
  title={Preference-Performance Dissociation in VR Navigation: 
         Comparing Foveal and Peripheral Visual Guidance},
  author={[Your Name]},
  year={2025},
  howpublished={GitHub repository},
  url={https://github.com/yourusername/vr-navigation-analysis}
}
```

## 📊 Data Availability

All datasets are included in the `Data analysis/` folder:
- **Foveal/Peripheral Sessions**: Objective performance metrics (N=22)
- **NASA TLX Clean**: Workload ratings (6 dimensions × 2 conditions)
- **Survey Data Cleaned**: Preference and Likert scale responses
- **Sentiment Analysis**: Free-text response coding

**Ethics**: Study conducted with informed consent, participant anonymity preserved.

## 🤝 Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/improvement`)
3. Commit changes (`git commit -m 'Add improvement'`)
4. Push to branch (`git push origin feature/improvement`)
5. Open a Pull Request

## 📧 Contact

For questions about the analysis or data:
- Open an issue on GitHub
- Email: [your.email@example.com]

## 📜 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Participants who volunteered for the study
- Research team for data collection and validation
- Open-source community for excellent Python tools

---

**Last Updated**: October 2025  
**Status**: Analysis Complete ✅ | Ready for Publication 📝
