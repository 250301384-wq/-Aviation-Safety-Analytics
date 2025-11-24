import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# Color palette for consistent styling
COLOR_PALETTE = {
    'primary': '#1f77b4',
    'secondary': '#ff7f0e', 
    'danger': '#d62728',
    'success': '#2ca02c',
    'warning': '#ffbb78',
    'era_1': '#8c564b',
    'era_2': '#e377c2',
    'era_3': '#7f7f7f'
}

def set_clean_chart_style(fig, title, width=800, height=400):
    """
    Set clean chart style with transparent background
    """
    fig.update_layout(
        title=dict(
            text=title,
            x=0.5,
            xanchor='center',
            font=dict(size=16, color='black', family="Arial, sans-serif")
        ),
        plot_bgcolor='rgba(0,0,0,0)',  # Transparent
        paper_bgcolor='rgba(0,0,0,0)', # Transparent
        width=width,
        height=height,
        font=dict(color='black', family="Arial, sans-serif"),
        xaxis=dict(
            gridcolor='lightgray',
            gridwidth=0.5,
            showline=True,
            linecolor='black',
            linewidth=1
        ),
        yaxis=dict(
            gridcolor='lightgray',
            gridwidth=0.5,
            showline=True,
            linecolor='black', 
            linewidth=1
        ),
        showlegend=True,
        legend=dict(
            bgcolor='rgba(255,255,255,0.9)',
            bordercolor='gray',
            borderwidth=1
        )
    )
    return fig

def create_annual_trend_chart(df):
    """
    Create main annual crashes trend chart (similar to provided image but improved)
    """
    fig = go.Figure()
    
    # Main trend line
    fig.add_trace(go.Scatter(
        x=df['year'], 
        y=df['crashes'],
        mode='lines',
        name='Annual Crashes',
        line=dict(color=COLOR_PALETTE['danger'], width=2.5),
        hovertemplate='<b>%{x}</b><br>Crashes: %{y}<extra></extra>'
    ))
    
    # 10-year moving average
    fig.add_trace(go.Scatter(
        x=df['year'],
        y=df['crashes_10yr_ma'], 
        mode='lines',
        name='10-Year Moving Average',
        line=dict(color=COLOR_PALETTE['primary'], width=3, dash='dot')
    ))
    
    fig = set_clean_chart_style(fig, "Annual Airplane Crashes Trend (1908-2009)")
    fig.update_xaxes(
        title_text="Year",
        tickangle=45,
        tickmode='linear',
        dtick=10
    )
    fig.update_yaxes(title_text="Number of Crashes")
    
    return fig

def create_era_comparison_chart(df):
    """Create crashes vs flights comparison by era"""
    fig = go.Figure()
    
    # Crashes
    fig.add_trace(go.Scatter(
        x=df['year'], y=df['crashes'],
        name='Crashes',
        line=dict(color=COLOR_PALETTE['danger'], width=2),
        yaxis='y1'
    ))
    
    # Flights (secondary axis)
    fig.add_trace(go.Scatter(
        x=df['year'], y=df['flights_thousands'],
        name='Flights (Thousands)',
        line=dict(color=COLOR_PALETTE['primary'], width=2),
        yaxis='y2'
    ))
    
    fig = set_clean_chart_style(fig, "Crashes vs Flight Volume Trend")
    fig.update_layout(
        yaxis1=dict(title="Number of Crashes", side='left'),
        yaxis2=dict(title="Flights (Thousands)", side='right', overlaying='y')
    )
    
    return fig

def create_safety_metrics_dashboard(df):
    """Create key safety metrics dashboard"""
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        latest_year = df['year'].max()
        latest_crashes = df[df['year'] == latest_year]['crashes'].iloc[0]
        st.metric(
            f"Crashes in {latest_year}",
            f"{latest_crashes}",
            help="Most recent year in dataset"
        )
    
    with col2:
        peak_year = df.loc[df['crashes'].idxmax(), 'year']
        peak_crashes = df['crashes'].max()
        st.metric(
            "Peak Crash Year",
            f"{peak_year}",
            delta=f"{peak_crashes} crashes",
            help="Year with highest number of crashes"
        )
    
    with col3:
        total_crashes = df['crashes'].sum()
        st.metric(
            "Total Crashes (1908-2009)",
            f"{total_crashes:,}",
            help="Sum of all crashes in the dataset"
        )
    
    with col4:
        safety_improvement = ((df['crash_rate_per_k_flights'].iloc[0] - df['crash_rate_per_k_flights'].iloc[-1]) 
                            / df['crash_rate_per_k_flights'].iloc[0] * 100)
        st.metric(
            "Crash Rate Improvement",
            f"{safety_improvement:.1f}%",
            help="Reduction in crash rate per thousand flights"
        )

def create_crash_rate_chart(df):
    """Create crash rate per thousand flights chart"""
    fig = px.line(
        df, x='year', y='crash_rate_per_k_flights',
        title='Crash Rate per Thousand Flights'
    )
    
    fig = set_clean_chart_style(fig, "Crash Rate per Thousand Flights (1908-2009)")
    fig.update_traces(line_color=COLOR_PALETTE['secondary'], line_width=2.5)
    fig.update_yaxes(title_text="Crashes per Thousand Flights")
    
    return fig

def create_era_breakdown_chart(df):
    """Create breakdown by historical eras"""
    era_data = df.groupby('era').agg({
        'crashes': 'sum',
        'fatalities': 'sum',
        'flights_thousands': 'sum'
    }).reset_index()
    
    era_data['crash_rate'] = (era_data['crashes'] / era_data['flights_thousands'] * 1000).round(3)
    
    fig = px.bar(
        era_data,
        x='era',
        y='crash_rate',
        color='era',
        title='Average Crash Rate by Historical Era',
        text='crash_rate'
    )
    
    fig = set_clean_chart_style(fig, "Average Crash Rate by Historical Era")
    fig.update_traces(texttemplate='%{text:.3f}', textposition='outside')
    
    return fig

# Additional utility functions that might be needed
def create_decadal_barchart(df):
    """Create decadal bar chart"""
    decadal_data = df.groupby((df['year'] // 10) * 10)['crashes'].mean().reset_index()
    decadal_data.columns = ['decade', 'avg_crashes']
    
    fig = px.bar(
        decadal_data, 
        x='decade', 
        y='avg_crashes',
        title='Average Crashes per Decade'
    )
    
    fig = set_clean_chart_style(fig, "Average Crashes per Decade")
    fig.update_traces(marker_color=COLOR_PALETTE['primary'])
    
    return fig

def create_comparison_chart(df):
    """Alternative comparison chart"""
    return create_era_comparison_chart(df)