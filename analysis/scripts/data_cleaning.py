"""
Data Cleaning Script for Cybersecurity Awareness Research
Author: Abhishek Chautala
Date: January 2025

This script cleans and validates the raw survey data, handling missing values,
outliers, and creating derived variables for analysis.
"""

import pandas as pd
import numpy as np
from datetime import datetime
import sys
import os

# Configuration
RANDOM_SEED = 42
np.random.seed(RANDOM_SEED)

# File paths
RAW_DATA_PATH = '../../data/raw/survey_responses_anonymized.csv'
OUTPUT_PATH = '../../data/processed/cleaned_data.csv'
REPORT_PATH = '../results/data_quality_report.txt'

def load_data(filepath):
    """Load raw survey data"""
    try:
        df = pd.read_csv(filepath)
        print(f"✓ Successfully loaded {len(df)} rows from {filepath}")
        return df
    except FileNotFoundError:
        print(f"✗ Error: File not found at {filepath}")
        print("  Please ensure the raw data file exists in the data/raw/ directory")
        sys.exit(1)

def validate_data(df):
    """Validate data structure and content"""
    print("\n--- Data Validation ---")
    
    # Check expected columns
    expected_cols = [
        'respondent_id', 'age_group', 'gender', 'education_level',
        'years_experience', 'industry_type', 'specific_industry',
        'received_training', 'password_update_frequency', 'mfa_usage_frequency'
        # Add more expected columns
    ]
    
    missing_cols = [col for col in expected_cols if col not in df.columns]
    if missing_cols:
        print(f"⚠ Warning: Missing expected columns: {missing_cols}")
    else:
        print("✓ All expected columns present")
    
    # Check for duplicates
    duplicates = df.duplicated().sum()
    print(f"{'✓' if duplicates == 0 else '⚠'} Duplicates found: {duplicates}")
    
    # Check data types
    print(f"✓ Data shape: {df.shape}")
    
    return df

def handle_missing_values(df):
    """Handle missing values based on variable type"""
    print("\n--- Handling Missing Values ---")
    
    # Calculate missing percentage for each column
    missing_pct = (df.isnull().sum() / len(df)) * 100
    
    # Report columns with missing values
    cols_with_missing = missing_pct[missing_pct > 0]
    if len(cols_with_missing) > 0:
        print("Columns with missing values:")
        for col, pct in cols_with_missing.items():
            print(f"  {col}: {pct:.2f}%")
    else:
        print("✓ No missing values found")
    
    # Remove rows with >10% missing data
    threshold = 0.10 * df.shape[1]
    rows_to_remove = df.isnull().sum(axis=1) > threshold
    print(f"Removing {rows_to_remove.sum()} rows with >{threshold} missing values")
    df = df[~rows_to_remove]
    
    # Impute categorical variables with mode
    categorical_cols = df.select_dtypes(include=['object']).columns
    for col in categorical_cols:
        if df[col].isnull().sum() > 0:
            mode_value = df[col].mode()[0]
            df[col].fillna(mode_value, inplace=True)
            print(f"  Imputed {col} with mode: {mode_value}")
    
    # Impute numerical variables with median
    numerical_cols = df.select_dtypes(include=['int64', 'float64']).columns
    for col in numerical_cols:
        if df[col].isnull().sum() > 0:
            median_value = df[col].median()
            df[col].fillna(median_value, inplace=True)
            print(f"  Imputed {col} with median: {median_value}")
    
    return df

def detect_outliers(df):
    """Detect and handle outliers in numerical variables"""
    print("\n--- Outlier Detection ---")
    
    numerical_cols = ['years_experience']  # Add more as needed
    
    for col in numerical_cols:
        if col in df.columns:
            Q1 = df[col].quantile(0.25)
            Q3 = df[col].quantile(0.75)
            IQR = Q3 - Q1
            
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR
            
            outliers = ((df[col] < lower_bound) | (df[col] > upper_bound)).sum()
            print(f"  {col}: {outliers} outliers detected")
            
            # Cap outliers instead of removing
            df[col] = df[col].clip(lower=lower_bound, upper=upper_bound)
    
    return df

def create_derived_variables(df):
    """Create derived variables for analysis"""
    print("\n--- Creating Derived Variables ---")
    
    # Create binary tech/non-tech variable if not exists
    if 'industry_type' in df.columns:
        df['is_tech'] = (df['industry_type'] == 'Tech').astype(int)
        print("✓ Created 'is_tech' binary variable")
    
    # Create security score (example composite variable)
    # This would be based on multiple security practice variables
    security_vars = ['mfa_usage_frequency', 'password_update_frequency']
    available_vars = [v for v in security_vars if v in df.columns]
    
    if available_vars:
        print(f"✓ Security score based on: {available_vars}")
        # Implement actual scoring logic here
    
    # Create age group numeric for correlation analysis
    if 'age_group' in df.columns:
        age_mapping = {
            '18-25': 1,
            '26-35': 2,
            '36-45': 3,
            '46-55': 4,
            '56+': 5
        }
        df['age_numeric'] = df['age_group'].map(age_mapping)
        print("✓ Created 'age_numeric' variable")
    
    return df

def validate_consistency(df):
    """Check for logical inconsistencies"""
    print("\n--- Consistency Validation ---")
    
    inconsistencies = 0
    
    # Example: Check if training frequency makes sense with training received
    if 'received_training' in df.columns and 'training_frequency' in df.columns:
        inconsistent = (df['received_training'] == 'No') & (df['training_frequency'] != 'Never')
        if inconsistent.sum() > 0:
            print(f"⚠ {inconsistent.sum()} inconsistencies in training variables")
            inconsistencies += inconsistent.sum()
            # Fix inconsistencies
            df.loc[inconsistent, 'training_frequency'] = 'Never'
    
    if inconsistencies == 0:
        print("✓ No major inconsistencies found")
    
    return df

def generate_quality_report(df, output_path):
    """Generate data quality report"""
    print("\n--- Generating Quality Report ---")
    
    report = []
    report.append("="*60)
    report.append("DATA QUALITY REPORT")
    report.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append("="*60)
    report.append("")
    
    # Basic statistics
    report.append("BASIC STATISTICS")
    report.append("-"*60)
    report.append(f"Total Rows: {len(df)}")
    report.append(f"Total Columns: {len(df.columns)}")
    report.append(f"Memory Usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
    report.append("")
    
    # Missing values
    report.append("MISSING VALUES")
    report.append("-"*60)
    missing = df.isnull().sum()
    if missing.sum() == 0:
        report.append("No missing values")
    else:
        for col, count in missing[missing > 0].items():
            pct = (count / len(df)) * 100
            report.append(f"{col}: {count} ({pct:.2f}%)")
    report.append("")
    
    # Data types
    report.append("DATA TYPES")
    report.append("-"*60)
    for dtype, cols in df.dtypes.groupby(df.dtypes).items():
        report.append(f"{dtype}: {len(cols)} columns")
    report.append("")
    
    # Industry distribution
    if 'industry_type' in df.columns:
        report.append("INDUSTRY DISTRIBUTION")
        report.append("-"*60)
        dist = df['industry_type'].value_counts()
        for industry, count in dist.items():
            pct = (count / len(df)) * 100
            report.append(f"{industry}: {count} ({pct:.2f}%)")
        report.append("")
    
    # Save report
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, 'w') as f:
        f.write('\n'.join(report))
    
    print(f"✓ Report saved to {output_path}")
    
    # Also print to console
    print("\n" + '\n'.join(report))

def save_cleaned_data(df, output_path):
    """Save cleaned data"""
    print(f"\n--- Saving Cleaned Data ---")
    
    # Create output directory if it doesn't exist
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Save to CSV
    df.to_csv(output_path, index=False)
    print(f"✓ Cleaned data saved to {output_path}")
    print(f"  Final shape: {df.shape}")
    
    return df

def main():
    """Main execution function"""
    print("="*60)
    print("CYBERSECURITY AWARENESS DATA CLEANING")
    print("="*60)
    
    # Check if verify-only mode
    verify_only = '--verify-only' in sys.argv
    
    # Load data
    df = load_data(RAW_DATA_PATH)
    
    # Validate structure
    df = validate_data(df)
    
    if verify_only:
        print("\n✓ Verification complete (--verify-only mode)")
        return
    
    # Clean data
    df = handle_missing_values(df)
    df = detect_outliers(df)
    df = create_derived_variables(df)
    df = validate_consistency(df)
    
    # Generate quality report
    generate_quality_report(df, REPORT_PATH)
    
    # Save cleaned data
    df = save_cleaned_data(df, OUTPUT_PATH)
    
    print("\n" + "="*60)
    print("✓ DATA CLEANING COMPLETE")
    print("="*60)

if __name__ == "__main__":
    main()