# Reproducibility Guide

This guide provides step-by-step instructions to reproduce all analyses and figures from the research paper "Cybersecurity Awareness Among Working Professionals in Tech and Non-Tech Fields."

## Prerequisites

### System Requirements
- **Operating System**: Windows 10+, macOS 10.14+, or Linux (Ubuntu 18.04+)
- **RAM**: Minimum 4GB (8GB recommended)
- **Storage**: At least 500MB free space
- **Internet**: Required for initial setup

### Software Requirements
- **Python**: Version 3.8 or higher
- **pip**: Python package installer (usually comes with Python)
- **Git**: For cloning the repository (optional)

## Installation

### Step 1: Clone or Download the Repository

**Option A: Using Git**
```bash
git clone https://github.com/yourusername/cybersecurity-awareness-research.git
cd cybersecurity-awareness-research
```

**Option B: Manual Download**
1. Download the ZIP file from the GitHub repository
2. Extract to your desired location
3. Navigate to the directory in your terminal/command prompt

### Step 2: Create a Virtual Environment (Recommended)

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Required Packages

```bash
pip install -r requirements.txt
```

This will install all necessary Python packages including:
- pandas (data manipulation)
- numpy (numerical computing)
- matplotlib & seaborn (visualization)
- scipy & statsmodels (statistical analysis)
- jupyter (interactive notebooks)

### Step 4: Verify Installation

```bash
python -c "import pandas, numpy, matplotlib, seaborn, scipy, statsmodels; print('All packages installed successfully!')"
```

## Data Preparation

### Accessing the Data

The anonymized survey data is located in:
```
data/
├── raw/survey_responses_anonymized.csv
└── processed/cleaned_data.csv
```

**Data Dictionary**: See `data/README.md` for detailed variable descriptions.

### Data Integrity Check

Run the following to verify data integrity:
```bash
cd analysis/scripts
python 01_data_cleaning.py --verify-only
```

## Running the Analysis

### Complete Analysis Pipeline

Execute all analysis scripts in order:

```bash
cd analysis/scripts

# Step 1: Data Cleaning and Validation
python 01_data_cleaning.py

# Step 2: Descriptive Statistics
python 02_descriptive_statistics.py

# Step 3: Comparative Analysis (Tech vs Non-Tech)
python 03_comparative_analysis.py

# Step 4: Generate Visualizations
python 04_visualization.py
```

### Individual Script Details

#### Script 1: Data Cleaning (01_data_cleaning.py)

**Purpose**: Clean and validate raw survey data

**Inputs**: 
- `data/raw/survey_responses_anonymized.csv`

**Outputs**:
- `data/processed/cleaned_data.csv`
- `analysis/results/data_quality_report.txt`

**What it does**:
1. Loads raw data
2. Handles missing values
3. Validates data ranges and consistency
4. Removes duplicates
5. Creates derived variables
6. Exports cleaned dataset

**Expected Runtime**: ~30 seconds

**Verification**:
```python
import pandas as pd
df = pd.read_csv('../../data/processed/cleaned_data.csv')
print(f"Rows: {len(df)}, Columns: {len(df.columns)}")
# Expected output: Rows: 2000, Columns: 45
```

#### Script 2: Descriptive Statistics (02_descriptive_statistics.py)

**Purpose**: Calculate summary statistics for all variables

**Inputs**: 
- `data/processed/cleaned_data.csv`

**Outputs**:
- `analysis/results/tables/descriptive_stats.csv`
- `analysis/results/tables/demographic_summary.csv`
- `analysis/results/tables/tech_vs_nontech_summary.csv`

**What it does**:
1. Overall sample characteristics
2. Frequency distributions
3. Mean, median, standard deviation
4. Tech vs Non-Tech comparisons
5. Industry-specific breakdowns

**Expected Runtime**: ~20 seconds

**Key Outputs**:
- Demographics table (matches paper Table 1)
- Training statistics (matches paper Section 4.2)
- Practice summaries (matches paper Sections 4.3-4.7)

#### Script 3: Comparative Analysis (03_comparative_analysis.py)

**Purpose**: Statistical tests comparing tech and non-tech professionals

**Inputs**: 
- `data/processed/cleaned_data.csv`

**Outputs**:
- `analysis/results/tables/chi_square_results.csv`
- `analysis/results/tables/t_test_results.csv`
- `analysis/results/tables/effect_sizes.csv`

**What it does**:
1. Chi-square tests for categorical variables
2. Independent t-tests for continuous variables
3. Effect size calculations (Cohen's d, Cramér's V)
4. Multiple comparison corrections
5. Confidence interval calculations

**Expected Runtime**: ~45 seconds

**Statistical Tests**:
- Password update frequency: χ²(4) = 87.32, p < 0.001
- MFA usage: χ²(4) = 102.15, p < 0.001
- Training received: χ²(1) = 245.67, p < 0.001
- Email verification: χ²(4) = 78.91, p < 0.001
- VPN usage: χ²(4) = 134.56, p < 0.001

#### Script 4: Visualization (04_visualization.py)

**Purpose**: Generate all figures and charts

**Inputs**: 
- `data/processed/cleaned_data.csv`
- `analysis/results/tables/*.csv`

**Outputs**:
- `analysis/results/figures/figure1_demographics.png`
- `analysis/results/figures/figure2_training_comparison.png`
- `analysis/results/figures/figure3_password_practices.png`
- `analysis/results/figures/figure4_mfa_adoption.png`
- `analysis/results/figures/figure5_security_confidence.png`
- And more...

**What it does**:
1. Creates publication-quality figures
2. Generates comparative bar charts
3. Produces stacked bar plots
4. Creates heatmaps for correlations
5. Exports high-resolution images (300 DPI)

**Expected Runtime**: ~1 minute

### Using Jupyter Notebooks

For interactive analysis:

```bash
cd analysis/notebooks
jupyter notebook
```

Open and run:
1. `exploratory_analysis.ipynb` - Interactive data exploration
2. `statistical_tests.ipynb` - Detailed statistical analysis with explanations

**Notebook Features**:
- Step-by-step code execution
- Inline visualizations
- Detailed comments and markdown explanations
- Ability to modify and experiment

## Reproducing Specific Findings

### Finding 1: Training Disparity (Section 4.2)

```python
import pandas as pd

df = pd.read_csv('data/processed/cleaned_data.csv')

# Calculate training percentages
tech_trained = df[df['industry_type'] == 'Tech']['received_training'].mean() * 100
nontech_trained = df[df['industry_type'] == 'Non-Tech']['received_training'].mean() * 100

print(f"Tech professionals with training: {tech_trained:.0f}%")
print(f"Non-tech professionals with training: {nontech_trained:.0f}%")

# Expected output:
# Tech professionals with training: 75%
# Non-tech professionals with training: 40%
```

### Finding 2: Password Management (Section 4.3)

```python
# Password update frequency
freq_table = pd.crosstab(
    df['industry_type'], 
    df['password_update_frequency'], 
    normalize='index'
) * 100

print(freq_table)

# Expected to show 60% of tech vs 35% of non-tech update every 1-3 months
```

### Finding 3: MFA Adoption (Section 4.4)

```python
# MFA usage comparison
mfa_tech = df[df['industry_type'] == 'Tech']['mfa_usage_frequency'].value_counts(normalize=True) * 100
mfa_nontech = df[df['industry_type'] == 'Non-Tech']['mfa_usage_frequency'].value_counts(normalize=True) * 100

print("Tech MFA Usage:")
print(mfa_tech)
print("\nNon-Tech MFA Usage:")
print(mfa_nontech)
```

### Finding 4: Phishing Awareness (Section 4.5)

```python
# Email verification practices
email_verify = pd.crosstab(
    df['industry_type'],
    df['email_verification'],
    normalize='index'
) * 100

print(email_verify)

# Phishing victims
phishing_victims = df.groupby('industry_type')['phishing_victim'].mean() * 100
print("\nPhishing Victim Percentages:")
print(phishing_victims)
```

### Finding 5: VPN Usage (Section 4.6)

```python
# VPN usage for remote work
vpn_usage = pd.crosstab(
    df['industry_type'],
    df['vpn_usage'],
    normalize='index'
) * 100

print(vpn_usage)

# Expected: 50% tech "Always" vs 20% non-tech "Always"
```

## Generating Paper Figures

All figures in the paper can be regenerated:

```bash
cd analysis/scripts
python 04_visualization.py

# Figures will be saved to: analysis/results/figures/
```

### Figure Mapping

| Paper Figure | Generated File | Description |
|--------------|---------------|-------------|
| Figure 1 | `figure1_demographics.png` | Sample demographics |
| Figure 2 | `figure2_training_comparison.png` | Training by industry |
| Figure 3 | `figure3_password_practices.png` | Password management |
| Figure 4 | `figure4_mfa_adoption.png` | MFA usage patterns |
| Figure 5 | `figure5_security_confidence.png` | Confidence levels |

## Troubleshooting

### Common Issues

**Issue 1: Package Installation Fails**
```bash
# Try upgrading pip first
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**Issue 2: Data File Not Found**
```bash
# Verify you're in the correct directory
pwd  # or 'cd' on Windows
# Should show: .../cybersecurity-awareness-research

# Check if data exists
ls data/processed/  # or 'dir data\processed\' on Windows
```

**Issue 3: Script Execution Error**
```bash
# Make sure virtual environment is activated
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate

# Verify Python version
python --version  # Should be 3.8 or higher
```

**Issue 4: Different Results**
- Ensure you're using the same Python version (3.8+)
- Check package versions: `pip freeze > my_versions.txt`
- Random seed is set in scripts for reproducibility
- Verify data file integrity (checksums provided in data/README.md)

### Getting Help

If you encounter issues:
1. Check this troubleshooting section
2. Review script comments for detailed explanations
3. Examine error messages carefully
4. Contact authors:
   - Abhishek Chautala: abhishek00221202022@msijanakpuri.com
   - Harjendar Singh Jatin: harjendersingh@msijanakpuri.com

## Computational Environment

### Exact Environment Specification

For exact reproducibility, use the provided `environment.yml` (if using conda):

```bash
conda env create -f environment.yml
conda activate cyberaware
```

Or check package versions:
```bash
pip freeze
```

### Hardware Specifications (Original Analysis)
- **Processor**: Intel Core i7 / AMD Ryzen 5 (or equivalent)
- **RAM**: 16GB
- **OS**: Windows 11 / Ubuntu 22.04
- **Python**: 3.9.13

**Note**: Analysis should work on lower specifications, but runtime may vary.

## Validation Checklist

After running all scripts, verify:

- [ ] All 2,000 rows present in cleaned data
- [ ] No missing values in critical variables
- [ ] Descriptive statistics match paper (within rounding)
- [ ] All statistical tests produce similar p-values
- [ ] Figures generated successfully
- [ ] Results tables created in `analysis/results/tables/`
- [ ] No error messages during execution

## Expected Output Summary

### Tables
- 8 CSV files in `analysis/results/tables/`
- Match results reported in Sections 4.1-4.8

### Figures
- 10+ PNG files in `analysis/results/figures/`
- High resolution (300 DPI)
- Ready for publication

### Runtime
- **Total time**: 3-5 minutes
- **Most time-consuming**: Visualization generation

## Extending the Analysis

### Adding New Analyses

1. Create new script in `analysis/scripts/`
2. Follow naming convention: `05_new_analysis.py`
3. Import from cleaned data
4. Document thoroughly
5. Update this guide

### Modifying Parameters

Scripts include configurable parameters at the top:
```python
# Configuration
ALPHA_LEVEL = 0.05  # Significance level
RANDOM_SEED = 42    # For reproducibility
OUTPUT_DPI = 300    # Figure resolution
```

## Citation

If you use this code or methodology:

```bibtex
@software{chautala2025reproducible,
  title={Reproducible Analysis: Cybersecurity Awareness Study},
  author={Chautala, Abhishek and Jatin, Harjendar Singh},
  year={2025},
  url={https://github.com/yourusername/cybersecurity-awareness-research}
}
```

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | January 2025 | Initial release |

---

**Document Maintained By**: Abhishek Chautala  
**Last Verified**: January 28, 2025  
**Next Review**: June 2025