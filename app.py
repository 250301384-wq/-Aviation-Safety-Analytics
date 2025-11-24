import streamlit as st

# 正确的导入方式
try:
    # 方式1：直接导入 sections 模块中的函数
    from sections.intro import show as intro_show
    from sections.overview import show as overview_show
    from sections.deep_dives import show as deep_dives_show
    from sections.conclusions import show as conclusions_show
except ImportError:
    # 方式2：如果上面失败，尝试相对导入
    import sys
    import os
    sys.path.append(os.path.dirname(__file__))
    from sections.intro import show as intro_show
    from sections.overview import show as overview_show
    from sections.deep_dives import show as deep_dives_show
    from sections.conclusions import show as conclusions_show

# 应用配置
st.set_page_config(
    page_title="Aviation Safety Trends (1908-2009)",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义CSS - 清洁背景
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
        font-weight: bold;
    }
    .metric-card {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #1f77b4;
        margin: 0.5rem 0;
    }
    /* 清洁透明背景 */
    .stApp {
        background-color: white;
    }
    .css-1d391kg, .css-12oz5g7 {
        background-color: white;
    }
    /* 透明图表容器 */
    .stPlotlyChart, .stPyplot {
        background: transparent;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # 侧边栏导航
    st.sidebar.title("✈️ Navigation")
    section = st.sidebar.radio(
        "Select Analysis Module:",
        ["Introduction", "Data Overview", "Deep Analysis", "Conclusions"]
    )

    # 页面路由
    if section == "Introduction":
        intro_show()
    elif section == "Data Overview":
        overview_show()
    elif section == "Deep Analysis":
        deep_dives_show()
    elif section == "Conclusions":
        conclusions_show()

    # 页脚
    st.sidebar.markdown("---")
    st.sidebar.info("**Aviation Safety Analytics** v1.0 | Data: 1908-2009")

if __name__ == "__main__":
    main()