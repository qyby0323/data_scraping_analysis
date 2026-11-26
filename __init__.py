#!/usr/bin/env python
# -*-coding:utf-8-*-
# file:__init__.py
# author:焦文韬
# datetime:2025/12/29 15:15
# $software:PyCharm

"""
题目二：网络数据抓取与信息分析 - 《爬取实时AQI并生成城市空气质量排行榜》

学习目标：
    初步体验使用Requests库获取网页内容，并使用BeautifulSoup解析HTML，从而获取环境监测的实时数据。

任务描述：
    从网站（https://www.aqistudy.cn/historydata/index.php），爬取20-30个重要城市的空气质量指数月统计数据，
    每个城市一个文件(.csv)，存放在文件系统中；然后利用Streamlit框架，做一个简单的数据分析页面。

数据对比需求：
    1. 选择某个城市后，可以看到该城市的空气质量变化的趋势折线图
    2. 多个城市的对比数据；选择某个月份后，我们列出前20个城市的数据，柱状图对比
    3. 可以选择任意2个城市，进行数据对比，选择相应合适的图形

备注：
    也可以选择其他网站的数据爬取（例如：https://aqicn.org/ 等）抓取中国主要50-70个城市的实时AQI数据，并进行简单分析。
    数据爬取的目标页面：Air Pollution in China

技术提示：
    1. 网页请求与内容获取：
       - 使用 requests 库向目标网址发送GET请求
       - 检查返回状态码是否为200（成功），并打印出网页内容的前500个字符，初步观察数据结构
    
    2. 数据解析与提取：
       - 使用 BeautifulSoup 解析获取到的HTML内容
       - 通过浏览器的“开发者工具”（F12）观察目标数据的HTML结构。通常城市名称和AQI值位于特定的HTML标签内（如 <div>, <span> 等）
       - 编写代码，定位到包含城市和AQI信息的HTML元素，并提取出至少10个城市的名称和其对应的AQI数值。提示：你可能需要根据 class 或 id 属性来定位
    
    3. 数据清洗与展示：
       - 将提取出的数据存储到一个Python列表或Pandas DataFrame中
       - 注意：提取的AQI可能是字符串形式，需要转换为整数
       - 根据AQI数值对城市进行排序，输出“空气质量最好”和“空气质量最差”的3个城市
       - 将结果用条形图可视化

细节提示与要求：
    - 重要：在爬取前，检查网站的 robots.txt 文件（一般在网站根目录下），并尊重网站的爬虫协议。在代码中使用 time.sleep(1) 避免过快请求
    - 安装库：pip install requests beautifulsoup4
    - 使用 requests.get(url).text 获取网页文本
    - 使用 BeautifulSoup(html_text, 'html.parser') 创建解析对象
    - 使用 soup.find_all() 方法查找所有相关元素
    - 数据清洗时，注意处理可能存在的缺失值或异常字符
"""

# 项目主包的初始化文件
# 定义了整个data_scraping_analysis项目的说明和功能概述