"""
Descriptive Statistics Script for Cybersecurity Awareness Research
Author: Abhishek Chautala
Date: January 2025

This script calculates comprehensive descriptive statistics for all variables
in the cybersecurity awareness study.
"""

import pandas as pd
import numpy as np
import os
from scipy import stats

# Configuration
INPUT_PATH = '../../data/processed/cleaned_data.csv'
OUTPUT_DIR = '../results/tables/'

def load_data():
    """Load cleaned data"""
    try:
        df = pd.read_csv(INPUT_PATH)
        print(f"✓ Loaded {len(df)} rows from cleaned data")
        return df
    except FileNotFoundError:
        print(f"✗ Error: Cleaned data not found at {INPUT_PATH}")
        print("  Please run 01_data_cleaning.py first")
        exit(1)

def calculate_demographics(df):
    """Calculate demographic statistics"""
    print("\n--- Demographics Analysis ---")
    
    demographics = {}
    
    # Age distribution
    if 'age_group' in df.columns:
        age_dist = df['age_group'].value_counts(normalize=True) * 100
        demographics['Age Distribution'] = age_dist
        print("Age Distribution:")
        for age, pct in age_dist.items():
            print(f"  {age}: {pct:.1f}%")
    
    # Gender distribution
    if 'gender' in df.columns:
        gender_dist = df['gender'].value_counts(normalize=True) * 100
        demographics['Gender Distribution'] = gender_dist
        print("\nGender Distribution:")
        for gender, pct in gender_dist.items():
            print(f"  {gender}: {pct:.1f}%")
    
    # Industry distribution
    if 'industry_type' in df.columns:
        industry_dist = df['industry_type'].value_counts(normalize=True) * 100
        demographics['Industry Type'] = industry_dist
        print("\nIndustry Type Distribution:")
        for ind, pct in industry_dist.items():
            print(f"  {ind}: {pct:.1f}%")
    
    # Experience distribution
    if 'years_experience' in df.columns:
        exp_stats = {
            'Mean': df['years_experience'].mean(),
            'Median': df['years_experience'].median(),
            'Std Dev': df['years_experience'].std(),
            'Min': df['years_experience'].min(),
            'Max': df['years_experience'].max()
        }
        print("\nYears of Experience:")
        for stat, value in exp_stats.items():
            print(f"  {stat}: {value:.2f}")
    
    return demographics

def calculate_training_stats(df):
    """Calculate cybersecurity training statistics"""
    print("\n--- Training Statistics ---")
    
    training_stats = {}
    
    # Overall training received
    if 'received_training' in df.columns:
        training_pct = (df['received_training'] == 'Yes').mean() * 100
        training_stats['Overall Training'] = training_pct
        print(f"Received Training: {training_pct:.1f}%")
    
    # By industry type
    if 'industry_type' in df.columns and 'received_training' in df.columns:
        by_industry = df.groupby('industry_type')['received_training'].apply(
            lambda x: (x == 'Yes').mean() * 100
        )
        training_stats['By Industry'] = by_industry
        print("\nTraining by Industry:")
        for ind, pct in by_industry.items():
            print(f"  {ind}: {pct:.1f}%")
    
    # Training frequency
    if 'training_frequency' in df.columns:
        freq_dist = df['training_frequency'].value_counts(normalize=True) * 100
        print("\nTraining Frequency:")
        for freq, pct in freq_dist.items():
            print(f"  {freq}: {pct:.1f}%")
    
    return training_stats

def calculate_password_stats(df):
    """Calculate password management statistics"""
    print("\n--- Password Management Statistics ---")
    
    password_stats = {}
    
    # Password update frequency
    if 'password_update_frequency' in df.columns:
        update_dist = df['password_update_frequency'].value_counts(normalize=True) * 100
        print("Password Update Frequency:")
        for freq, pct in update_dist.items():
            print(f"  {freq}: {pct:.1f}%")
    
    # By industry type
    if 'industry_type' in df.columns and 'password_update_frequency' in df.columns:
        by_industry = pd.crosstab(
            df['industry_type'],
            df['password_update_frequency'],
            normalize='index'
        ) * 100
        password_stats['By Industry'] = by_industry
        print("\nPassword Updates by Industry (%):")
        print(by_industry.to_string())
    
    # Password reuse
    if 'password_reuse' in df.columns:
        reuse_dist = df['password_reuse'].value_counts(normalize=True) * 100
        print("\nPassword Reuse:")
        for option, pct in reuse_dist.items():
            print(f"  {option}: {pct:.1f}%")
    
    # Password manager usage
    if 'password_manager_use' in df.columns:
        pm_usage = (df['password_manager_use'] == 'Yes').mean() * 100
        print(f"\nPassword Manager Usage: {pm_usage:.1f}%")
    
    return password_stats

def calculate_mfa_stats(df):
    """Calculate MFA adoption statistics"""
    print("\n--- MFA Statistics ---")
    
    mfa_stats = {}
    
    # MFA awareness
    if 'mfa_awareness' in df.columns:
        awareness = (df['mfa_awareness'] == 'Yes').mean() * 100
        print(f"MFA Awareness: {awareness:.1f}%")
    
    # MFA usage frequency
    if 'mfa_usage_frequency' in df.columns:
        usage_dist = df['mfa_usage_frequency'].value_counts(normalize=True) * 100
        print("\nMFA Usage Frequency:")
        for freq, pct in usage_dist.items():
            print(f"  {freq}: {pct:.1f}%")
    
    # By industry type
    if 'industry_type' in df.columns and 'mfa_usage_frequency' in df.columns:
        by_industry = pd.crosstab(
            df['industry_type'],
            df['mfa_usage_frequency'],
            normalize='index'
        ) * 100
        print("\nMFA Usage by Industry (%):")
        print(by_industry.to_string())
        
        # Specific comparison: "Always" usage
        always_usage = df.groupby('industry_type')['mfa_usage_frequency'].apply(
            lambda x: (x == 'Always').mean() * 100
        )
        print("\n'Always' Use MFA:")
        for ind, pct in always_usage.items():
            print(f"  {ind}: {pct:.1f}%")
    
    return mfa_stats

def calculate_phishing_stats(df):
    """Calculate phishing awareness statistics"""
    print("\n--- Phishing Awareness Statistics ---")
    
    phishing_stats = {}
    
    # Email verification
    if 'email_verification' in df.columns:
        verify_dist = df['email_verification'].value_counts(normalize=True) * 100
        print("Email Verification Frequency:")
        for freq, pct in verify_dist.items():
            print(f"  {freq}: {pct:.1f}%")
    
    # Phishing victims
    if 'phishing_victim' in df.columns:
        victims = (df['phishing_victim'] == 'Yes').mean() * 100
        print(f"\nPhishing Victims: {victims:.1f}%")
        
        # By industry
        if 'industry_type' in df.columns:
            by_industry = df.groupby('industry_type')['phishing_victim'].apply(
                lambda x: (x == 'Yes').mean() * 100
            )
            print("\nPhishing Victims by Industry:")
            for ind, pct in by_industry.items():
                print(f"  {ind}: {pct:.1f}%")
    
    # Phishing confidence
    if 'phishing_awareness' in df.columns:
        confidence_dist = df['phishing_awareness'].value_counts(normalize=True) * 100
        print("\nPhishing Identification Confidence:")
        for level, pct in confidence_dist.items():
            print(f"  {level}: {pct:.1f}%")
    
    return phishing_stats

def calculate_vpn_stats(df):
    """Calculate VPN usage statistics"""
    print("\n--- VPN Usage Statistics ---")
    
    vpn_stats = {}
    
    # VPN awareness
    if 'vpn_awareness' in df.columns:
        awareness = (df['vpn_awareness'] == 'Yes').mean() * 100
        print(f"VPN Awareness: {awareness:.1f}%")
    
    # VPN usage
    if 'vpn_usage' in df.columns:
        usage_dist = df['vpn_usage'].value_counts(normalize=True) * 100
        print("\nVPN Usage Frequency:")
        for freq, pct in usage_dist.items():
            print(f"  {freq}: {pct:.1f}%")
    
    # By industry type
    if 'industry_type' in df.columns and 'vpn_usage' in df.columns:
        by_industry = df.groupby('industry_type')['vpn_usage'].apply(
            lambda x: (x == 'Always').mean() * 100
        )
        print("\n'Always' Use VPN by Industry:")
        for ind, pct in by_industry.items():
            print(f"  {ind}: {pct:.1f}%")
    
    # Public WiFi usage
    if 'public_wifi_usage' in df.columns:
        wifi_dist = df['public_wifi_usage'].value_counts(normalize=True) * 100
        print("\nPublic WiFi Usage:")
        for freq, pct in wifi_dist.items():
            print(f"  {freq}: {pct:.1f}%")
    
    return vpn_stats

def calculate_confidence_stats(df):
    """Calculate security confidence statistics"""
    print("\n--- Security Confidence Statistics ---")
    
    confidence_stats = {}
    
    # Threat identification confidence
    if 'threat_identification_confidence' in df.columns:
        conf_dist = df['threat_identification_confidence'].value_counts(normalize=True) * 100
        print("Threat Identification Confidence:")
        for level, pct in conf_dist.items():
            print(f"  {level}: {pct:.1f}%")
        
        # By industry
        if 'industry_type' in df.columns:
            # High confidence (4 or 5)
            df['high_confidence'] = df['threat_identification_confidence'].isin([4, 5])
            by_industry = df.groupby('industry_type')['high_confidence'].mean() * 100
            print("\nHigh Confidence by Industry:")
            for ind, pct in by_industry.items():
                print(f"  {ind}: {pct:.1f}%")
    
    # Top security concerns
    if 'top_security_concern' in df.columns:
        concerns = df['top_security_concern'].value_counts(normalize=True) * 100
        print("\nTop Security Concerns:")
        for concern, pct in concerns.items():
            print(f"  {concern}: {pct:.1f}%")
    
    return confidence_stats

def save_summary_tables(df):
    """Save all summary tables to CSV"""
    print("\n--- Saving Summary Tables ---")
    
    # Create output directory
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    # Overall descriptive statistics
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    desc_stats = df[numeric_cols].describe()
    desc_stats.to_csv(f"{OUTPUT_DIR}descriptive_stats.csv")
    print(f"✓ Saved descriptive_stats.csv")
    
    # Demographics summary
    demo_summary = pd.DataFrame({
        'Variable': ['Age', 'Gender', 'Industry', 'Experience'],
        'n': [
            df['age_group'].count() if 'age_group' in df.columns else 0,
            df['gender'].count() if 'gender' in df.columns else 0,
            df['industry_type'].count() if 'industry_type' in df.columns else 0,
            df['years_experience'].count() if 'years_experience' in df.columns else 0
        ]
    })
    demo_summary.to_csv(f"{OUTPUT_DIR}demographic_summary.csv", index=False)
    print(f"✓ Saved demographic_summary.csv")
    
    # Tech vs Non-Tech comparison
    if 'industry_type' in df.columns:
        comparison_vars = [
            'received_training',
            'password_update_frequency',
            'mfa_usage_frequency',
            'email_verification',
            'vpn_usage'
        ]
        
        available_vars = [v for v in comparison_vars if v in df.columns]
        
        if available_vars:
            tech_vs_nontech = pd.DataFrame()
            for var in available_vars:
                tech_vs_nontech[var] = df.groupby('industry_type')[var].value_counts(normalize=True) * 100
            
            tech_vs_nontech.to_csv(f"{OUTPUT_DIR}tech_vs_nontech_summary.csv")
            print(f"✓ Saved tech_vs_nontech_summary.csv")
    
    print(f"\n✓ All tables saved to {OUTPUT_DIR}")

def main():
    """Main execution function"""
    print("="*60)
    print("DESCRIPTIVE STATISTICS ANALYSIS")
    print("="*60)
    
    # Load data
    df = load_data()
    
    # Calculate all statistics
    calculate_demographics(df)
    calculate_training_stats(df)
    calculate_password_stats(df)
    calculate_mfa_stats(df)
    calculate_phishing_stats(df)
    calculate_vpn_stats(df)
    calculate_confidence_stats(df)
    
    # Save tables
    save_summary_tables(df)
    
    print("\n" + "="*60)
    print("✓ DESCRIPTIVE ANALYSIS COMPLETE")
    print("="*60)

if __name__ == "__main__":
    main()