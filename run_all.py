#!/usr/bin/env python
# -*-coding:utf-8-*-
# file:run_all.py
# author:焦文韬
# datetime:2025/12/29 15:45
# $software:PyCharm

# 导入os库，用于操作系统相关功能，如文件路径操作
import os
# 导入subprocess库，用于执行外部命令
import subprocess
# 导入sys库，用于获取Python解释器相关信息
import sys

# 获取项目根目录的绝对路径
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def run_scraper():
    """
    运行AQI数据爬取脚本
    """
    # 打印开始抓取数据的信息
    print("开始抓取 AQI 数据...")
    # 构建爬虫脚本的完整路径
    scraper_path = os.path.join(BASE_DIR, "aqi_scraper", "scraper.py")
    # 使用subprocess运行爬虫脚本，check=True表示如果命令失败则抛出异常
    subprocess.run([sys.executable, scraper_path], check=True)
    # 打印数据抓取完成的信息
    print("数据抓取完成")


def run_streamlit():
    """
    启动Streamlit Web应用
    """
    # 打印启动应用的信息
    print("启动 Streamlit 应用...")
    # 构建应用脚本的完整路径
    app_path = os.path.join(BASE_DIR, "aqi_app", "app.py")
    # 使用subprocess运行Streamlit应用
    subprocess.run(["streamlit", "run", app_path])


if __name__ == "__main__":
    # 当脚本作为主程序运行时，先运行爬虫脚本获取数据
    run_scraper()
    # 然后启动Streamlit Web应用
    run_streamlit()

