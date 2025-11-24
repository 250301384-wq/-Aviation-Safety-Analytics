import streamlit as st
import pandas as pd
from utils.io import load_data, validate_data_quality
from utils.prep import clean_and_validate_data, calculate_era_statistics
from utils.viz import (create_annual_trend_chart, create_safety_metrics_dashboard, 
                      create_crash_rate_chart, create_era_breakdown_chart)

def show():
    st.title("📊 Data Overview")
    
    # Load data
    df = load_data()
    if df is None:
        st.error("Unable to load data")
        return
    
    # Data validation section
    with st.expander("🔍 Data Quality Report", expanded=True):
        col1, col2 = st.columns(2)
        
        with col1:
            # Basic data info
            st.subheader("Dataset Information")
            st.write(f"**Time Period**: {df['year'].min()} - {df['year'].max()}")
            st.write(f"**Total Years**: {len(df)} years")
            st.write(f"**Total Crashes**: {df['crashes'].sum():,}")
            st.write(f"**Total Fatalities**: {df['fatalities'].sum():,}")
            
        with col2:
            # Data quality validation
            st.subheader("Quality Checks")
            quality_issues = validate_data_quality(df)
            for issue in quality_issues:
                if "passed" in issue.lower():
                    st.success(f"✅ {issue}")
                else:
                    st.warning(f"⚠️ {issue}")
    
    # Clean data
    df_clean = clean_and_validate_data(df)
    
    st.markdown("---")
    
    # Key metrics dashboard
    st.subheader("Key Safety Metrics")
    create_safety_metrics_dashboard(df_clean)
    
    st.markdown("---")
    
    # Main trend chart
    st.subheader("Annual Crashes Trend")
    fig_trend = create_annual_trend_chart(df_clean)
    st.plotly_chart(fig_trend, use_container_width=True)
    
    # Additional charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Crash Rate Evolution")
        fig_rate = create_crash_rate_chart(df_clean)
        st.plotly_chart(fig_rate, use_container_width=True)
    
    with col2:
        st.subheader("Safety by Historical Era")
        fig_era = create_era_breakdown_chart(df_clean)
        st.plotly_chart(fig_era, use_container_width=True)
    
    # Era statistics
    st.subheader("Historical Era Analysis")
    era_stats = calculate_era_statistics(df_clean)
    st.dataframe(era_stats, use_container_width=True)
    
    # Raw data section
    with st.expander("📁 Raw Data Preview"):
        st.dataframe(df_clean, use_container_width=True)
        
        # Data download
        csv = df_clean.to_csv(index=False)
        st.download_button(
            label="📥 Download CSV Data",
            data=csv,
            file_name="aviation_safety_1908_2009.csv",
            mime="text/csv",
            help="Download the complete dataset as CSV"
        )
    
    # Data management
    with st.expander("🛠️ Data Management"):
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("🔄 Clear Cache & Reload"):
                st.cache_data.clear()
                st.success("Cache cleared! Refresh the page to reload data.")
        
        with col2:
            if st.button("📊 Regenerate Sample Data"):
                from utils.io import generate_historical_aviation_data
                generate_historical_aviation_data()
                st.cache_data.clear()
                st.success("Data regenerated! Refresh to see updates.")