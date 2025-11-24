import streamlit as st
import base64
from PIL import Image
import os

# 正确的导入方式
try:
    from sections.intro import show as intro_show
    from sections.overview import show as overview_show
    from sections.deep_dives import show as deep_dives_show
    from sections.conclusions import show as conclusions_show
except ImportError:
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
    .university-logo {
        text-align: center;
        margin: 10px 0;
    }
    .university-logo img {
        max-width: 100%;
        height: auto;
        border-radius: 8px;
    }
    .info-section {
        background-color: #f8f9fa;
        padding: 15px;
        border-radius: 8px;
        margin: 10px 0;
        border-left: 4px solid #1f77b4;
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

def load_image(image_path):
    """加载图片文件"""
    try:
        if os.path.exists(image_path):
            image = Image.open(image_path)
            return image
        else:
            st.sidebar.warning(f"图片未找到: {image_path}")
            return None
    except Exception as e:
        st.sidebar.error(f"加载图片错误: {e}")
        return None

def main():
    # 侧边栏 - 大学Logo
    st.sidebar.markdown('<div class="university-logo">', unsafe_allow_html=True)
    
    # 加载WUT图片
    wut_logo = load_image("WUT.jpg")
    if wut_logo:
        st.sidebar.image(wut_logo, use_column_width=True, caption="Wuhan University of Technology")
    
    # 加载EFREI图片
    efrei_logo = load_image("EFREI.jpg")
    if efrei_logo:
        st.sidebar.image(efrei_logo, use_column_width=True, caption="EFREI Paris")
    
    st.sidebar.markdown('</div>', unsafe_allow_html=True)
    
    st.sidebar.markdown("---")
    
    # 项目信息部分
    st.sidebar.markdown("### 📋 Project Information")
    
    # GitHub URL
    st.sidebar.markdown('<div class="info-section">', unsafe_allow_html=True)
    st.sidebar.markdown("**🌐 GitHub Repository:**")
    st.sidebar.markdown("[Aviation-Safety-Analytics](https://github.com/your-username/Aviation-Safety-Analytics)")
    st.sidebar.markdown('</div>', unsafe_allow_html=True)
    
    # 课程信息
    st.sidebar.markdown('<div class="info-section">', unsafe_allow_html=True)
    st.sidebar.markdown("**📚 Course:**")
    st.sidebar.markdown("Data Visualization")
    st.sidebar.markdown('</div>', unsafe_allow_html=True)
    
    # 学生信息
    st.sidebar.markdown('<div class="info-section">', unsafe_allow_html=True)
    st.sidebar.markdown("**👨‍🎓 Student:**")
    st.sidebar.markdown("Weixia Zhang")
    st.sidebar.markdown('</div>', unsafe_allow_html=True)
    
    st.sidebar.markdown("---")
    
    # 数据质量检查状态
    st.sidebar.markdown("### ✅ Data Quality Status")
    
    # 模拟数据质量检查结果
    try:
        from utils.io import load_data, validate_data_quality
        df = load_data()
        if df is not None:
            quality_issues = validate_data_quality(df)
            
            st.sidebar.markdown('<div class="info-section">', unsafe_allow_html=True)
            st.sidebar.markdown("**📊 Data Quality Check:**")
            
            if "All data quality checks passed" in quality_issues:
                st.sidebar.success("✅ All checks passed")
                st.sidebar.markdown(f"• Period: {df['year'].min()}-{df['year'].max()}")
                st.sidebar.markdown(f"• Records: {len(df)} years")
                st.sidebar.markdown(f"• Total crashes: {df['crashes'].sum():,}")
            else:
                st.sidebar.warning("⚠️ Some issues detected")
                for issue in quality_issues:
                    st.sidebar.markdown(f"• {issue}")
            
            st.sidebar.markdown('</div>', unsafe_allow_html=True)
    except Exception as e:
        st.sidebar.error(f"Data quality check failed: {e}")
    
    st.sidebar.markdown("---")
    
    # 导航菜单
    st.sidebar.markdown("### ✈️ Navigation Menu")
    section = st.sidebar.radio(
        "Select Analysis Module:",
        ["Introduction", "Data Overview", "Deep Analysis", "Conclusions"],
        label_visibility="collapsed"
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
    st.sidebar.markdown("""
    <div style='text-align: center; color: #666; font-size: 0.8rem;'>
        <strong>Aviation Safety Analytics Platform</strong><br>
        v1.0 | Data: 1908-2009<br>
        Developed for Data Visualization Course
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()