#!/usr/bin/env python
# -*-coding:utf-8-*-
# file:aqi_app.py
# author:焦文韬
# datetime:2025/12/29 15:18
# $software:PyCharm

# 导入streamlit库，用于创建Web应用界面
import streamlit as st
# 导入pandas库，用于数据处理和分析
import pandas as pd
# 导入plotly.express库，用于创建交互式图表
import plotly.express as px
# 导入os库，用于操作系统相关功能，如文件路径操作
import os
# 导入sys库，用于系统相关功能，如修改模块搜索路径
import sys

# 将项目根目录添加到模块搜索路径中，以便导入其他模块
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
# 从aqi_analysis模块导入load_city_data和top_bottom_cities函数
from aqi_analysis.analysis import load_city_data, top_bottom_cities

# 设置数据目录路径
DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
# 获取数据目录中所有CSV文件的城市名称列表
CITIES = [f.replace(".csv", "") for f in os.listdir(DATA_DIR) if f.endswith(".csv")]

# 设置应用标题
st.title("中国主要城市 AQI 数据分析")

# 在侧边栏创建分析模式选择框
mode = st.sidebar.selectbox("选择分析模式", ["单城市趋势", "多城市对比", "任意2城市对比"])

# 根据选择的分析模式执行相应功能
if mode == "单城市趋势":
    # 在主界面显示城市选择框
    city = st.selectbox("选择城市", CITIES)
    # 加载所选城市的AQI数据
    df = load_city_data(city)
    # 使用Plotly创建折线图显示AQI趋势
    fig = px.line(df, x="date", y="AQI", title=f"{city} AQI 趋势")
    # 在Streamlit界面中显示图表
    st.plotly_chart(fig)

elif mode == "多城市对比":
    # 显示月份输入框，默认值为"2025-12"
    month = st.text_input("输入月份 (YYYY-MM)", "2025-12")
    # 获取指定月份AQI最低的前20个城市
    top, _ = top_bottom_cities(month)
    # 将结果转换为DataFrame
    top_df = pd.DataFrame(top)
    # 使用Plotly创建柱状图显示前20城市平均AQI
    fig = px.bar(top_df, x="city", y="avg_aqi", title=f"{month} 前20城市平均AQI")
    # 在Streamlit界面中显示图表
    st.plotly_chart(fig)

elif mode == "任意2城市对比":
    # 显示第一个城市选择框，默认选择第一个城市
    city1 = st.selectbox("选择城市1", CITIES, index=0)
    # 显示第二个城市选择框，默认选择第二个城市
    city2 = st.selectbox("选择城市2", CITIES, index=1)
    # 加载第一个城市的AQI数据
    df1 = load_city_data(city1)
    # 加载第二个城市的AQI数据
    df2 = load_city_data(city2)
    # 按日期合并两个城市的AQI数据，并为列名添加后缀以区分
    merged = pd.merge(df1, df2, on="date", suffixes=(f"_{city1}", f"_{city2}"))
    # 使用Plotly创建折线图对比两个城市的AQI
    fig = px.line(merged, x="date", y=[f"AQI_{city1}", f"AQI_{city2}"],
                  title=f"{city1} vs {city2} AQI 对比")
    # 在Streamlit界面中显示图表
    st.plotly_chart(fig)
