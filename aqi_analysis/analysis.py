#!/usr/bin/env python
# -*-coding:utf-8-*-
# file:analysis.py
# author:焦文韬
# datetime:2025/12/29 15:17
# $software:PyCharm

# 导入pandas库，用于数据处理和分析
import pandas as pd
# 导入os库，用于操作系统相关功能，如文件路径操作
import os

# 获取项目根目录的绝对路径
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
# 构建数据目录的路径
DATA_DIR = os.path.join(BASE_DIR, "data")


def load_city_data(city):
    """
    读取单个城市 AQI 数据
    
    参数:
        city (str): 城市名称
    
    返回:
        pandas.DataFrame: 包含该城市AQI数据的DataFrame
    
    异常:
        FileNotFoundError: 当指定城市CSV文件不存在时抛出异常
    """
    # 构建城市数据文件的完整路径
    file_path = os.path.join(DATA_DIR, f"{city}.csv")
    # 检查文件是否存在
    if not os.path.exists(file_path):
        # 如果文件不存在，抛出文件未找到异常
        raise FileNotFoundError(f"{city}.csv 不存在")

    # 使用pandas读取CSV文件
    df = pd.read_csv(file_path)
    # 将date列转换为datetime类型，如果转换失败则设置为NaT（Not a Time）
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    # 删除AQI列中为空的行
    df = df.dropna(subset=["AQI"])
    # 返回处理后的DataFrame
    return df


def top_bottom_cities(month, top_n=20):
    """
    统计某个月 AQI 平均值，返回前 top_n 和后 top_n 城市
    
    参数:
        month (str): 月份，格式为"YYYY-MM"
        top_n (int): 返回城市数量，默认为20
    
    返回:
        tuple: 包含最佳空气质量城市列表和最差空气质量城市列表的元组
    """
    # 初始化结果列表
    results = []

    # 遍历数据目录中的所有文件
    for file in os.listdir(DATA_DIR):
        # 检查文件是否为CSV格式
        if not file.endswith(".csv"):
            continue

        # 从文件名中提取城市名称（去掉.csv后缀）
        city = file.replace(".csv", "")
        # 加载该城市的AQI数据
        df = load_city_data(city)

        # 筛选指定月份的数据
        df_month = df[df["date"].dt.strftime("%Y-%m") == month]
        # 如果该月份没有数据，则跳过
        if df_month.empty:
            continue

        # 计算该城市在指定月份的平均AQI值
        avg_aqi = df_month["AQI"].mean()
        # 将城市和平均AQI值添加到结果列表
        results.append({
            "city": city,
            "avg_aqi": round(avg_aqi, 2)  # 保留两位小数
        })

    # 将结果转换为DataFrame
    result_df = pd.DataFrame(results)
    # 按AQI平均值升序排序
    result_df = result_df.sort_values("avg_aqi")

    # 获取AQI最低的前top_n个城市（空气质量最好的城市）
    best = result_df.head(top_n).to_dict(orient="records")
    # 获取AQI最高的后top_n个城市（空气质量最差的城市）
    worst = result_df.tail(top_n).to_dict(orient="records")

    # 返回最佳和最差城市列表
    return best, worst
