# Project Setup Guide

## Quick Start

Follow these steps to set up your cybersecurity awareness research repository:

### 1. Initial Setup

```bash
# Clone or download this repository
git clone https://github.com/yourusername/cybersecurity-awareness-research.git
cd cybersecurity-awareness-research

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Add Your Research Materials

#### Add Your Paper
1. Place your research paper PDF in the `paper/` directory:
   - Rename it to `manuscript.pdf`
   - Also add your certificate as `certificate.pdf`

#### Add Your Data
1. Prepare your anonymized survey data as a CSV file
2. Place it in `data/raw/` directory
3. Name it `survey_responses_anonymized.csv`
4. Ensure all personally identifiable information is removed

**Important**: See `data/README.md` for the expected data structure and variable names.

#### Add Figures
1. Place all figures used in your paper in `paper/figures/`
2. Use descriptive names (e.g., `figure1_demographics.png`)

### 3. Test the Analysis Pipeline

If you want to test the analysis scripts before adding real data:

```bash
cd analysis/scripts

# Generate sample synthetic data (for testing only)
python 00_generate_sample_data.py

# Run the analysis pipeline
python 01_data_cleaning.py
python 02_descriptive_statistics.py
```

### 4. Add Real Data

Once you have your actual anonymized survey data:

1. Replace `data/raw/survey_responses_anonymized.csv` with your real data
2. Ensure column names match those in `data/README.md`
3. Re-run the analysis scripts

### 5. Customize for Your Needs

#### Update README.md
- Add your GitHub username to all URLs
- Update any placeholder text
- Add specific details about your data collection

#### Update CITATION.cff
- Add your ORCID IDs (if you have them)
- Update the repository URL
- Add DOI when available (e.g., from Zenodo)

#### Customize Analysis Scripts
- Modify scripts in `analysis/scripts/` to add your specific analyses
- Add new visualization scripts as needed
- Update variable names if your data uses different naming

### 6. Initialize Git Repository

```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: Cybersecurity awareness research"

# Add remote (replace with your GitHub repository URL)
git remote add origin https://github.com/yourusername/cybersecurity-awareness-research.git

# Push to GitHub
git push -u origin main
```

### 7. Get a DOI (Optional but Recommended)

To make your research citable:

1. Go to [Zenodo.org](https://zenodo.org/)
2. Connect your GitHub repository
3. Create a release on GitHub
4. Zenodo will automatically create a DOI
5. Update README.md and CITATION.cff with the DOI

### 8. Share Your Research

Once everything is set up:

1. Make the repository public (if appropriate)
2. Share the link on social media, LinkedIn, etc.
3. Include the link in your paper submissions
4. Add the repository link to your CV/resume

## Directory Structure Overview

```
cybersecurity-awareness-research/
│
├── README.md                    # Main project documentation
├── LICENSE                      # CC BY 4.0 license
├── CITATION.cff                 # Citation metadata
├── .gitignore                   # Git ignore rules
├── requirements.txt             # Python dependencies
│
├── paper/                       # Your research paper
│   ├── README.md
│   ├── manuscript.pdf          # ← ADD YOUR PAPER HERE
│   ├── certificate.pdf         # ← ADD YOUR CERTIFICATE HERE
│   └── figures/                # ← ADD YOUR FIGURES HERE
│
├── data/                        # Survey data
│   ├── README.md               # Data dictionary
│   ├── raw/                    # ← ADD YOUR RAW DATA HERE
│   │   └── survey_responses_anonymized.csv
│   └── processed/              # Cleaned data (generated)
│       └── cleaned_data.csv
│
├── analysis/                    # Analysis code
│   ├── scripts/
│   │   ├── 00_generate_sample_data.py
│   │   ├── 01_data_cleaning.py
│   │   ├── 02_descriptive_statistics.py
│   │   ├── 03_comparative_analysis.py    # To be created
│   │   └── 04_visualization.py           # To be created
│   ├── notebooks/              # Jupyter notebooks
│   └── results/                # Generated results
│       ├── tables/
│       └── figures/
│
├── survey/                      # Survey materials
│   ├── questionnaire.pdf       # ← ADD YOUR QUESTIONNAIRE
│   └── survey_design.md
│
└── docs/                        # Documentation
    ├── methodology.md
    ├── reproducibility_guide.md
    └── ethics_statement.md
```

## Common Tasks

### Running the Full Analysis

```bash
cd analysis/scripts

# Clean data
python 01_data_cleaning.py

# Calculate statistics
python 02_descriptive_statistics.py

# Compare groups (tech vs non-tech)
python 03_comparative_analysis.py

# Generate visualizations
python 04_visualization.py
```

### Viewing Results

After running the analysis:
- Tables: `analysis/results/tables/`
- Figures: `analysis/results/figures/`
- Data quality report: `analysis/results/data_quality_report.txt`

### Adding New Analyses

1. Create new script in `analysis/scripts/`
2. Follow naming convention: `05_your_analysis.py`
3. Import from cleaned data: `../../data/processed/cleaned_data.csv`
4. Save results to: `../results/`
5. Update documentation

## Data Privacy Checklist

Before uploading any data, ensure:

- [ ] All names removed
- [ ] All email addresses removed
- [ ] All IP addresses removed
- [ ] Company names generalized or removed
- [ ] Specific job titles generalized
- [ ] Any free-text responses reviewed for PII
- [ ] Geographic data limited to regions (not addresses)
- [ ] Timestamps removed or generalized
- [ ] No data that could be used to re-identify participants

## Getting Help

### Issues with Setup
1. Check `docs/reproducibility_guide.md` for detailed instructions
2. Verify Python version: `python --version` (should be 3.8+)
3. Verify all packages installed: `pip list`

### Issues with Analysis
1. Check that data format matches `data/README.md`
2. Review error messages carefully
3. Ensure virtual environment is activated
4. Try running with sample data first

### Questions?
Contact the authors:
- Abhishek Chautala: abhishek00221202022@msijanakpuri.com
- Harjendar Singh Jatin: harjendersingh@msijanakpuri.com

## Best Practices

### Version Control
- Commit frequently with descriptive messages
- Don't commit large data files (use Git LFS if needed)
- Don't commit sensitive information
- Use `.gitignore` appropriately

### Code Quality
- Add comments to explain complex logic
- Use descriptive variable names
- Follow PEP 8 style guidelines
- Test code with sample data first

### Documentation
- Update README when making significant changes
- Document any modifications to analysis scripts
- Keep data dictionary up to date
- Note any deviations from original methodology

### Reproducibility
- Always set random seeds
- Document software versions
- Include all code and scripts
- Provide clear instructions

## Advanced Topics

### Creating Additional Visualizations

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv('../../data/processed/cleaned_data.csv')

# Create visualization
plt.figure(figsize=(10, 6))
sns.barplot(data=df, x='industry_type', y='mfa_usage_frequency')
plt.title('MFA Usage by Industry Type')
plt.savefig('../results/figures/custom_figure.png', dpi=300)
```

### Running Statistical Tests

```python
from scipy.stats import chi2_contingency

# Chi-square test
contingency = pd.crosstab(df['industry_type'], df['received_training'])
chi2, p_value, dof, expected = chi2_contingency(contingency)
print(f"Chi-square: {chi2:.2f}, p-value: {p_value:.4f}")
```

### Creating Interactive Dashboards

Consider using:
- Plotly for interactive visualizations
- Streamlit or Dash for web dashboards
- Jupyter notebooks for exploratory analysis

## Troubleshooting

### "Module not found" Error
```bash
pip install <module_name>
# or
pip install -r requirements.txt
```

### "File not found" Error
- Check you're in the correct directory
- Verify file paths are correct
- Ensure data files are in expected locations

### "Permission denied" Error
- Check file permissions
- Ensure you're not trying to write to read-only directories
- Try running with appropriate permissions

### Different Results from Paper
- Verify using same data
- Check random seed is set
- Confirm same software versions
- Review any data preprocessing steps

## Next Steps

After initial setup:

1. ✅ Verify all files are in place
2. ✅ Test analysis pipeline with sample data
3. ✅ Add your real anonymized data
4. ✅ Run full analysis
5. ✅ Review and validate results
6. ✅ Update documentation with findings
7. ✅ Push to GitHub
8. ✅ Get DOI from Zenodo
9. ✅ Share your research!

---

**Last Updated**: January 28, 2025  
**Maintained By**: Abhishek Chautala