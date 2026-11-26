#!/usr/bin/env python
# -*-coding:utf-8-*-
# file:aqi_scraper.py
# author:焦文韬
# datetime:2025/12/29 15:17
# $software:PyCharm

# 导入requests库，用于发起HTTP请求
import requests
# 导入pandas库，用于数据处理和分析
import pandas as pd
# 导入os库，用于操作系统相关功能，如文件路径操作
import os
# 导入time库，用于在请求之间添加延迟
import time
# 从datetime模块导入datetime类，用于处理日期时间
from datetime import datetime

# API访问令牌，用于访问WAQI API服务
# 优先从环境变量 WAQI_API_TOKEN 读取，避免把真实 Token 提交到公开仓库
API_TOKEN = os.environ.get("WAQI_API_TOKEN", "你的_API_Token")

# 设置数据存储目录路径，位于项目根目录下的data文件夹
DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
# 创建数据目录，如果不存在则创建
os.makedirs(DATA_DIR, exist_ok=True)

# 定义需要爬取AQI数据的城市列表，包含中国主要城市
CITIES = [
    "beijing","shanghai","guangzhou","shenzhen","chengdu","hangzhou","wuhan",
    "xian","nanjing","chongqing","tianjin","suzhou","dongguan","shenyang",
    "qingdao","dalian","jinan","fuzhou","changsha","ningbo","harbin","kunming",
    "zhengzhou","wuxi","xiamen","nanning","hefei","taiyuan","shijiazhuang","lanzhou",
]


def fetch_city_month_data(city):
    """
    获取指定城市的AQI数据
    
    参数:
        city (str): 城市名称
    
    返回:
        pandas.DataFrame: 包含该城市AQI数据的DataFrame，如果获取失败则返回None
    """
    # 构建API请求URL，包含城市名称和API令牌
    url = f"https://api.waqi.info/feed/{city}/?token={API_TOKEN}"
    # 发起GET请求获取数据，设置超时时间为10秒
    response = requests.get(url, timeout=10)
    # 检查HTTP响应状态码，如果不是200则表示请求失败
    if response.status_code != 200:
        # 打印错误信息
        print(f"[ERROR] {city} 请求失败")
        # 返回None表示请求失败
        return None

    # 将响应内容解析为JSON格式
    data = response.json()
    # 检查API返回的状态，如果不是"ok"则表示数据异常
    if data.get("status") != "ok":
        # 打印警告信息
        print(f"[WARNING] {city} 数据异常")
        # 返回None表示数据异常
        return None

    # 从API响应中提取每日预报数据，特别是PM2.5相关数据
    daily = data["data"].get("forecast", {}).get("daily", {})
    # 获取PM2.5数据列表
    pm25_list = daily.get("pm25", [])

    # 初始化记录列表，用于存储日期和AQI值
    records = []
    # 遍历PM2.5数据列表，提取日期和AQI值
    for item in pm25_list:
        # 获取日期
        date = item.get("day")
        # 获取AQI平均值
        aqi = item.get("avg")

        # 如果日期和AQI值都存在，则添加到记录列表
        if date and aqi is not None:
            records.append({
                "date": date,  # 日期
                "AQI": int(aqi)  # AQI值，转换为整数
            })

    # 如果没有获取到任何记录，则返回None
    if not records:
        return None

    # 将记录列表转换为pandas DataFrame
    df = pd.DataFrame(records)
    # 将date列转换为datetime类型
    df["date"] = pd.to_datetime(df["date"])
    # 按日期排序
    df = df.sort_values("date")

    # 返回处理后的DataFrame
    return df


def main():
    """
    主函数，遍历城市列表并抓取每个城市的AQI数据
    """
    # 遍历城市列表
    for city in CITIES:
        # 打印当前正在抓取的城市信息
        print(f"抓取 {city} 过去一个月 AQI 数据...")
        # 调用fetch_city_month_data函数获取城市AQI数据
        df = fetch_city_month_data(city)
        # 如果成功获取到数据
        if df is not None:
            # 构建CSV文件保存路径
            path = os.path.join(DATA_DIR, f"{city}.csv")
            # 将DataFrame保存为CSV文件，不包含索引
            df.to_csv(path, index=False)
            # 打印成功保存的信息
            print(f"[SUCCESS] 保存 {city}.csv ({len(df)} 条)")
        # 添加1秒延迟，避免请求过于频繁
        time.sleep(1)


if __name__ == "__main__":
    # 当脚本作为主程序运行时执行main函数
    main()
