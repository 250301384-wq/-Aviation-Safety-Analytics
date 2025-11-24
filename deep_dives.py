import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.io import load_data
from utils.prep import prepare_trend_analysis
from utils.viz import set_clean_chart_style, COLOR_PALETTE, create_era_comparison_chart

def show():
    st.title("🔍 Deep Analysis")
    
    df = load_data()
    if df is None:
        st.error("Unable to load data")
        return
    
    # Prepare data for advanced analysis
    df_analysis = prepare_trend_analysis(df)
    
    # Multi-dimensional comparison
    st.header("Multi-Dimensional Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Crashes vs Flight Volume")
        fig_comparison = create_era_comparison_chart(df_analysis)
        st.plotly_chart(fig_comparison, use_container_width=True)
    
    with col2:
        st.subheader("Year-over-Year Changes")
        
        # Filter out first year (no YoY data)
        yoy_data = df_analysis[df_analysis['crashes_yoy_pct'].notna()].copy()
        
        fig_yoy = go.Figure()
        fig_yoy.add_trace(go.Bar(
            x=yoy_data['year'],
            y=yoy_data['crashes_yoy_pct'],
            name='Crash Change %',
            marker_color=[COLOR_PALETTE['danger'] if x > 0 else COLOR_PALETTE['success'] for x in yoy_data['crashes_yoy_pct']]
        ))
        
        fig_yoy = set_clean_chart_style(fig_yoy, "Annual Crash Change Percentage")
        fig_yoy.update_xaxes(title_text="Year", tickangle=45)
        fig_yoy.update_yaxes(title_text="Year-over-Year Change (%)")
        fig_yoy.add_hline(y=0, line_dash="dash", line_color="black")
        
        st.plotly_chart(fig_yoy, use_container_width=True)
    
    st.markdown("---")
    
    # Cumulative trends
    st.header("Cumulative Trends Analysis")
    
    col3, col4 = st.columns(2)
    
    with col3:
        st.subheader("Cumulative Crashes")
        fig_cum_crashes = px.area(
            df_analysis, 
            x='year', 
            y='cumulative_crashes',
            title='Total Crashes Over Time'
        )
        fig_cum_crashes = set_clean_chart_style(fig_cum_crashes, "Cumulative Crashes (1908-2009)")
        fig_cum_crashes.update_traces(fillcolor=COLOR_PALETTE['danger'], line_color=COLOR_PALETTE['danger'])
        st.plotly_chart(fig_cum_crashes, use_container_width=True)
    
    with col4:
        st.subheader("Cumulative Fatalities")
        fig_cum_fatalities = px.area(
            df_analysis, 
            x='year', 
            y='cumulative_fatalities',
            title='Total Fatalities Over Time'
        )
        fig_cum_fatalities = set_clean_chart_style(fig_cum_fatalities, "Cumulative Fatalities (1908-2009)")
        fig_cum_fatalities.update_traces(fillcolor=COLOR_PALETTE['warning'], line_color=COLOR_PALETTE['warning'])
        st.plotly_chart(fig_cum_fatalities, use_container_width=True)
    
    st.markdown("---")
    
    # Moving averages analysis
    st.header("Trend Smoothing Analysis")
    
    fig_ma = go.Figure()
    
    # Original data
    fig_ma.add_trace(go.Scatter(
        x=df_analysis['year'], 
        y=df_analysis['crashes'],
        mode='markers',
        name='Annual Data',
        marker=dict(color=COLOR_PALETTE['primary'], size=4, opacity=0.6)
    ))
    
    # 5-year moving average
    fig_ma.add_trace(go.Scatter(
        x=df_analysis['year'], 
        y=df_analysis['crashes_5yr_ma'],
        mode='lines',
        name='5-Year Moving Average',
        line=dict(color=COLOR_PALETTE['secondary'], width=2)
    ))
    
    # 10-year moving average
    fig_ma.add_trace(go.Scatter(
        x=df_analysis['year'], 
        y=df_analysis['crashes_10yr_ma'],
        mode='lines',
        name='10-Year Moving Average',
        line=dict(color=COLOR_PALETTE['danger'], width=3)
    ))
    
    # 20-year moving average
    fig_ma.add_trace(go.Scatter(
        x=df_analysis['year'], 
        y=df_analysis['crashes_20yr_ma'],
        mode='lines',
        name='20-Year Moving Average',
        line=dict(color=COLOR_PALETTE['success'], width=2, dash='dash')
    ))
    
    fig_ma = set_clean_chart_style(fig_ma, "Trend Analysis with Moving Averages")
    st.plotly_chart(fig_ma, use_container_width=True)
    
    # Safety improvement analysis
    st.markdown("---")
    st.header("Safety Improvement Metrics")
    
    improvement_data = df_analysis[df_analysis['safety_improvement_rate'].notna()].copy()
    
    col5, col6 = st.columns(2)
    
    with col5:
        st.metric(
            "Average Annual Safety Improvement",
            f"{improvement_data['safety_improvement_rate'].mean():.2f}%",
            help="Average annual reduction in crash rate"
        )
    
    with col6:
        best_improvement = improvement_data.loc[improvement_data['safety_improvement_rate'].idxmax()]
        st.metric(
            "Best Safety Improvement Year",
            f"{best_improvement['year']}",
            delta=f"{best_improvement['safety_improvement_rate']:.2f}%",
            help="Year with highest safety improvement rate"
        )
    
    # Safety improvement trend
    fig_improvement = px.line(
        improvement_data,
        x='year',
        y='safety_improvement_rate',
        title='Annual Safety Improvement Rate'
    )
    fig_improvement = set_clean_chart_style(fig_improvement, "Safety Improvement Rate Over Time")
    fig_improvement.update_traces(line_color=COLOR_PALETTE['success'], line_width=2.5)
    fig_improvement.add_hline(y=0, line_dash="dash", line_color="red")
    fig_improvement.update_yaxes(title_text="Safety Improvement Rate (%)")
    
    st.plotly_chart(fig_improvement, use_container_width=True)