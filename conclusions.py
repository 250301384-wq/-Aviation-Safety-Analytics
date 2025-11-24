import streamlit as st
import pandas as pd
from utils.io import load_data
from utils.prep import prepare_trend_analysis

def show():
    st.title("🎯 Conclusions & Insights")
    
    df = load_data()
    if df is None:
        st.error("Unable to load data")
        return
    
    df_analysis = prepare_trend_analysis(df)
    
    # Key insights
    st.header("Key Insights")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.success("""
        ### ✅ Positive Trends
        
        - **Substantial Safety Improvement**: Crash rates decreased significantly over the century
        - **Technological Impact**: Major safety improvements correlate with technological advancements
        - **Operational Excellence**: Improved maintenance and pilot training contributed to safety
        - **Regulatory Effectiveness**: Enhanced safety regulations showed positive impact
        """)
    
    with col2:
        st.warning("""
        ### ⚠️ Areas for Consideration
        
        - **Early Aviation Risks**: High accident rates in pioneering years
        - **Fatality Management**: Need for continued focus on survivability
        - **Global Consistency**: Ensuring safety standards worldwide
        - **Emerging Challenges**: Addressing new risks from increased air traffic
        """)
    
    st.markdown("---")
    
    # Data-driven conclusions
    st.header("Data-Driven Conclusions")
    
    # Calculate key metrics
    total_period = df_analysis['year'].max() - df_analysis['year'].min()
    total_crashes = df_analysis['crashes'].sum()
    total_fatalities = df_analysis['fatalities'].sum()
    
    # Crash rate improvement
    initial_rate = df_analysis['crash_rate_per_k_flights'].iloc[0]
    final_rate = df_analysis['crash_rate_per_k_flights'].iloc[-1]
    crash_rate_improvement = ((initial_rate - final_rate) / initial_rate * 100)
    
    # Safety index improvement
    safety_improvement = df_analysis['safety_index'].iloc[-1] - df_analysis['safety_index'].iloc[0]
    
    st.info(f"""
    ### 📈 Quantitative Findings
    
    - **Analysis Period**: {total_period + 1} years ({df_analysis['year'].min()}-{df_analysis['year'].max()})
    - **Total Accidents**: {total_crashes:,} documented crashes
    - **Total Fatalities**: {total_fatalities:,} lives lost
    - **Crash Rate Improvement**: {crash_rate_improvement:.1f}% reduction per thousand flights
    - **Safety Index Gain**: +{safety_improvement:.1f} points over the century
    - **Peak Safety Era**: {df_analysis.loc[df_analysis['safety_index'].idxmax(), 'era']}
    """)
    
    # Recommendations
    st.header("Recommendations")
    
    recommendations = [
        {
            "category": "Technology & Innovation",
            "icon": "🔧",
            "items": [
                "Continue investment in safety-enhancing technologies",
                "Develop predictive maintenance systems",
                "Enhance flight data monitoring capabilities",
                "Implement advanced collision avoidance systems"
            ]
        },
        {
            "category": "Operations & Training", 
            "icon": "👨‍✈️",
            "items": [
                "Standardize global pilot training protocols",
                "Enhance air traffic management systems",
                "Implement comprehensive safety management systems",
                "Develop advanced simulation training"
            ]
        },
        {
            "category": "Data & Analytics",
            "icon": "📊",
            "items": [
                "Establish unified global safety database",
                "Develop real-time safety monitoring dashboards",
                "Implement predictive safety analytics",
                "Enhance safety data sharing protocols"
            ]
        },
        {
            "category": "Regulatory Framework",
            "icon": "⚖️",
            "items": [
                "Harmonize international safety standards",
                "Strengthen safety oversight capabilities",
                "Implement proactive safety regulation",
                "Enhance safety certification processes"
            ]
        }
    ]
    
    for rec in recommendations:
        with st.expander(f"{rec['icon']} {rec['category']} Recommendations"):
            for item in rec['items']:
                st.write(f"• {item}")
    
    # Future research directions
    st.header("Future Research Directions")
    
    st.markdown("""
    ### 🔬 Recommended Further Studies
    
    1. **Extended Timeline Analysis**: Include data beyond 2009 to capture recent trends
    2. **Geographic Analysis**: Compare safety performance across different regions
    3. **Aircraft Type Analysis**: Analyze safety records by specific aircraft models
    4. **Causal Factor Analysis**: Investigate root causes of accidents in different eras
    5. **Economic Impact Study**: Analyze the economic benefits of safety improvements
    6. **Technology Adoption Impact**: Study correlation between specific technologies and safety
    7. **Human Factors Evolution**: Analyze changes in human factor contributions over time
    8. **Weather & Environmental Impact**: Study environmental factor influences on safety
    """)
    
    # Summary
    st.markdown("---")
    st.success("""
    ### 🏁 Executive Summary
    
    Aviation safety has demonstrated remarkable improvement over the past century, transforming from 
    a high-risk endeavor to one of the safest modes of transportation. The data reveals a clear 
    trajectory of continuous safety enhancement, driven by technological innovation, operational 
    improvements, and effective regulatory frameworks.
    
    **The century-long trend shows that sustained focus on safety, coupled with data-driven insights 
    and technological advancement, can achieve extraordinary risk reduction in complex systems.**
    
    This analysis provides a foundation for understanding historical safety evolution and offers 
    valuable insights for guiding future safety initiatives in aviation and other high-risk industries.
    """)
    
    # Call to action
    with st.expander("🚀 Next Steps for Implementation"):
        st.markdown("""
        1. **Immediate** (0-6 months):
           - Share findings with key aviation safety organizations
           - Initiate cross-industry safety benchmarking
           - Develop safety metrics dashboard prototype
        
        2. **Short-term** (6-18 months):
           - Implement recommended training enhancements
           - Establish safety data sharing partnerships
           - Develop predictive safety models
        
        3. **Long-term** (18+ months):
           - Lead international safety standardization efforts
           - Pioneer next-generation safety technologies
           - Establish continuous safety improvement framework
        """)