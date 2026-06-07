import streamlit as st
from modules import calculus, geometry, linear_algebra

st.set_page_config(page_title="简单科学计算与可视化程序", layout="wide")

st.sidebar.title("科学计算程序")
module = st.sidebar.radio(
    "选择模块",
    ("微积分与矢量分析", "空间解析几何", "线性代数与矩阵分析")
)

if module == "微积分与矢量分析":
    calculus.render_page()
elif module == "空间解析几何":
    geometry.render_page()
elif module == "线性代数与矩阵分析":
    linear_algebra.render_page()
