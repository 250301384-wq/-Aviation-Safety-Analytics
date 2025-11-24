import streamlit as st
from utils.io import get_data_caveats
from utils.prep import get_key_assumptions

def show():
    st.markdown('<h1 class="main-header">✈️ Aviation Safety Trends Analysis (1908-2009)</h1>', unsafe_allow_html=True)
    
    # Project context
    st.markdown("""
    ## 📋 Project Context & Objectives
    
    This analysis explores 102 years of aviation safety data, from the pioneering days of flight in 1908 
    to the modern aviation era in 2009. The dataset captures the complete evolution of aviation safety 
    through major technological revolutions and operational improvements.
    """)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        ### 🎯 Analytical Objectives
        
        - **Trend Analysis**: Identify long-term patterns in aviation accidents
        - **Safety Evolution**: Track safety improvements across different technological eras
        - **Risk Assessment**: Analyze relationships between flight volume and accident rates
        - **Historical Insights**: Extract lessons from a century of aviation safety data
        
        ### 👥 Target Audience
        
        - **Aviation Regulators**: FAA, EASA, ICAO, and other safety authorities
        - **Airlines**: Safety management and operational teams
        - **Manufacturers**: Aircraft and systems safety engineers
        - **Researchers**: Aviation safety academics and analysts
        - **Insurance**: Aviation risk assessment professionals
        """)
    
    with col2:
        st.info("""
        **Quick Facts**
        
        - **Period**: 1908-2009 (102 years)
        - **Records**: Annual safety statistics
        - **Key Metrics**: Crashes, fatalities, flight volume
        - **Data Source**: Historical aviation safety databases
        """)
    
    st.markdown("---")
    
    # Data caveats and limitations
    st.warning("""
    **Data Caveats & Limitations**
    
    1. **Historical Coverage**: Early years may have incomplete reporting
    2. **Definition Changes**: Crash definitions evolved over the century
    3. **Reporting Standards**: Global reporting consistency improved over time
    4. **Data Sources**: Multiple historical databases with varying methodologies
    5. **Scope**: Focus on significant commercial and general aviation accidents
    """)
    
    # Key assumptions
    with st.expander("🔍 Key Analytical Assumptions"):
        assumptions = get_key_assumptions()
        for assumption, description in assumptions.items():
            st.write(f"**{assumption}**: {description}")
    
    # Data caveats details
    with st.expander("📊 Data Source Details"):
        caveats = get_data_caveats()
        for caveat, detail in caveats.items():
            st.write(f"**{caveat}**: {detail}")