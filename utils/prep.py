import pandas as pd
import numpy as np
import streamlit as st

def clean_and_validate_data(df):
    """
    Comprehensive data cleaning and validation
    """
    st.info("🔍 Performing data cleaning and validation...")
    
    validation_results = []
    
    # 1. Remove duplicates
    original_count = len(df)
    df = df.drop_duplicates(subset=['year'], keep='first')
    duplicates_removed = original_count - len(df)
    if duplicates_removed > 0:
        validation_results.append(f"Removed {duplicates_removed} duplicate records")
    
    # 2. Handle outliers using IQR method
    for column in ['crashes', 'fatalities', 'flights_thousands']:
        Q1 = df[column].quantile(0.25)
        Q3 = df[column].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        
        outliers = df[(df[column] < lower_bound) | (df[column] > upper_bound)]
        if len(outliers) > 0:
            validation_results.append(f"Found {len(outliers)} outliers in {column}")
    
    # 3. Data range validation
    year_range = f"{df['year'].min()}-{df['year'].max()}"
    validation_results.append(f"Data covers {year_range} ({len(df)} years)")
    
    # 4. Key statistics
    total_stats = {
        'Total Crashes': f"{df['crashes'].sum():,}",
        'Total Fatalities': f"{df['fatalities'].sum():,}",
        'Peak Crash Year': f"{df.loc[df['crashes'].idxmax(), 'year']}",
        'Safest Year': f"{df.loc[df['crashes'].idxmin(), 'year']}"
    }
    
    for stat, value in total_stats.items():
        validation_results.append(f"{stat}: {value}")
    
    # Display validation results
    for result in validation_results:
        st.write(f"• {result}")
    
    return df

def calculate_era_statistics(df):
    """Calculate statistics by historical era"""
    era_stats = df.groupby('era').agg({
        'crashes': ['count', 'sum', 'mean', 'std'],
        'fatalities': 'sum',
        'flights_thousands': 'sum',
        'crash_rate_per_k_flights': 'mean',
        'safety_index': 'mean'
    }).round(2)
    
    # Flatten column names
    era_stats.columns = ['Years', 'Total Crashes', 'Avg Crashes/Year', 'Std Crashes', 
                        'Total Fatalities', 'Total Flights', 'Avg Crash Rate', 'Avg Safety Index']
    
    return era_stats

def prepare_trend_analysis(df):
    """Prepare data for trend analysis"""
    # Cumulative metrics
    df['cumulative_crashes'] = df['crashes'].cumsum()
    df['cumulative_fatalities'] = df['fatalities'].cumsum()
    df['cumulative_flights'] = df['flights_thousands'].cumsum()
    
    # Rolling averages for different periods
    df['crashes_5yr_ma'] = df['crashes'].rolling(window=5, min_periods=1).mean()
    df['crashes_20yr_ma'] = df['crashes'].rolling(window=20, min_periods=1).mean()
    
    # Percentage changes
    df['crashes_yoy_pct'] = df['crashes'].pct_change() * 100
    df['flights_yoy_pct'] = df['flights_thousands'].pct_change() * 100
    
    # Safety improvement metric (negative = improvement)
    df['safety_improvement_rate'] = -df['crash_rate_per_k_flights'].pct_change() * 100
    
    return df

def get_key_assumptions():
    """Return key analytical assumptions"""
    return {
        "Data Consistency": "Reporting standards are reasonably consistent over time",
        "Technology Impact": "Safety improvements correlate with technological advancements",
        "Flight Growth": "Air travel volume shows steady growth pattern",
        "Reporting Completeness": "Major accidents are consistently reported throughout the period"
    }