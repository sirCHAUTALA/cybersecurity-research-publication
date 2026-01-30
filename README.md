# Cybersecurity Awareness Among Working Professionals in Tech and Non-Tech Fields

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.XXXXXXX.svg)](https://doi.org/10.5281/zenodo.XXXXXXX)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

## Authors
- **Abhishek Chautala** - Department of Computer Applications, Maharaja Surajmal Institute, New Delhi, India
- **Harjendar Singh Jatin** - Assistant Professor, Department of Computer Applications, Maharaja Surajmal Institute, New Delhi, India

## Abstract

In an increasingly digital world, cybersecurity awareness has become a critical aspect of both professional and personal security. However, the level of awareness and preparedness often varies between individuals working in tech-driven industries and those in non-tech fields. 

This study explores the cybersecurity awareness levels among working professionals from diverse sectors through a structured survey of **2000 professionals** across various industries. The research analyzes their knowledge of threats, security practices, and organizational policies, identifying key trends in cybersecurity behavior such as password management habits, phishing awareness, and the adoption of security measures like multi-factor authentication (MFA) and virtual private networks (VPNs).

## Key Findings

- **75%** of tech professionals received formal cybersecurity training vs. **40%** of non-tech professionals
- **60%** of tech professionals update passwords every 1-3 months vs. **35%** of non-tech professionals
- **65%** of tech employees use MFA regularly vs. **40%** of non-tech professionals
- **30%** of non-tech professionals admitted to falling victim to phishing attacks vs. **15%** of tech employees
- **20%** of non-tech employees were unaware of what MFA is

## Repository Structure

```
cybersecurity-awareness-research/
│
├── README.md                          # This file
├── LICENSE                            # CC BY 4.0 License
├── CITATION.cff                       # Citation metadata
├── .gitignore                         # Git ignore rules
│
├── paper/                             # Research paper and related materials
│   ├── manuscript.pdf                 # Published research paper
│   ├── supplementary_materials.pdf    # Additional materials
│   └── figures/                       # All figures used in paper
│
├── data/                              # Survey data (anonymized)
│   ├── raw/                          # Raw survey responses
│   ├── processed/                    # Cleaned and processed data
│   └── README.md                     # Data dictionary
│
├── analysis/                          # Analysis scripts and notebooks
│   ├── scripts/                      # Python analysis scripts
│   ├── notebooks/                    # Jupyter notebooks
│   └── results/                      # Generated tables and figures
│
├── survey/                            # Survey instruments
│   ├── questionnaire.pdf             # Survey questionnaire
│   └── survey_design.md              # Survey methodology
│
├── docs/                              # Additional documentation
│   ├── methodology.md                # Detailed methodology
│   ├── reproducibility_guide.md      # How to reproduce results
│   └── ethics_statement.md           # Ethics and privacy statement
│
└── requirements.txt                   # Python dependencies
```

## Getting Started

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/cybersecurity-awareness-research.git
cd cybersecurity-awareness-research
```

2. Install required packages:
```bash
pip install -r requirements.txt
```

### Reproducing the Analysis

1. Navigate to the analysis directory:
```bash
cd analysis/scripts
```

2. Run the analysis scripts in order:
```bash
python 01_data_cleaning.py
python 02_descriptive_statistics.py
python 03_comparative_analysis.py
python 04_visualization.py
```

3. View the results in `analysis/results/`

Detailed instructions are available in `docs/reproducibility_guide.md`.

## Data Availability

The survey data has been anonymized to protect participant privacy. All personally identifiable information has been removed. The processed dataset is available in the `data/processed/` directory.

**Data Dictionary**: See `data/README.md` for detailed variable descriptions.

## Citation

If you use this research or data in your work, please cite:

```bibtex
@article{chautala2025cybersecurity,
  title={Cybersecurity Awareness Among Working Professionals in Tech and Non-Tech Fields},
  author={Chautala, Abhishek and Jatin, Harjendar Singh},
  journal={[Journal Name]},
  year={2025},
  publisher={Maharaja Surajmal Institute},
  address={New Delhi, India}
}
```

Or use the CITATION.cff file for automatic citation generation.

## Key Contributions

This research contributes to the broader discourse on cybersecurity by:

1. Providing empirical evidence of the cybersecurity awareness gap between tech and non-tech professionals
2. Identifying specific areas where non-tech professionals require additional training
3. Offering actionable recommendations for organizations to improve cybersecurity posture
4. Advocating for a human-centric approach to digital security awareness

## Recommendations

Based on our findings, we recommend:

- **Regular Training**: Implement mandatory cybersecurity training for all employees, regardless of department
- **Simplified Security**: Make security tools user-friendly and accessible to non-technical staff
- **Awareness Campaigns**: Conduct ongoing phishing simulations and awareness campaigns
- **Policy Updates**: Regularly communicate and update cybersecurity policies
- **Multi-Factor Authentication**: Mandate MFA across all organizational accounts

## License

This work is licensed under a [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/).

You are free to:
- Share — copy and redistribute the material in any medium or format
- Adapt — remix, transform, and build upon the material for any purpose, even commercially

Under the following terms:
- Attribution — You must give appropriate credit, provide a link to the license, and indicate if changes were made.

## Contact

For questions or collaboration opportunities:

- **Abhishek Chautala**: abhishek00221202022@msijanakpuri.com
- **Harjendar Singh Jatin**: harjendersingh@msijanakpuri.com

## Acknowledgments

We thank all 2000 survey participants who contributed their time and insights to this research. We also acknowledge Maharaja Surajmal Institute for supporting this research.

## References

See the full paper for a complete list of references, including:
- IBM Security (2023) - Cost of a Data Breach Report
- Verizon (2022) - Data Breach Investigations Report
- Ponemon Institute (2021) - Cost of Phishing Study
- NIST Cybersecurity Framework
- And more...

---

**Publication ID**: 14290

**Last Updated**: January 2025