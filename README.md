````md
# 🌏 中国城市 AQI 数据爬取与分析系统  
（Data Scraping & Analysis of Air Quality Index）

本项目是一个完整的 **空气质量数据采集 + 数据分析 + 可视化展示** 系统，通过调用 **World Air Quality Index（WAQI）API** 自动抓取中国主要城市近一个月的 AQI 数据，并使用 **Pandas + Streamlit + Plotly** 对数据进行分析和可视化展示。

项目结构清晰，功能完整，适合作为 **数据采集课程设计 / Python 实践项目 / 数据分析综合实验**。

---

## 📌 项目功能

- ✅ 自动爬取中国主要城市 **近一个月 AQI 数据**
- ✅ 数据按城市分别保存为 CSV 文件
- ✅ 单城市 AQI 趋势分析
- ✅ 多城市 AQI 平均值对比
- ✅ 任意两城市 AQI 趋势对比
- ✅ Streamlit 可视化交互界面
- ✅ 一键运行（抓取 + 分析）

---

## 🗂️ 项目结构

```text
DATA_SCRAPING_ANALYSIS
│
├─ README.md                 # 项目说明文档
├─ requirements.txt          # 项目依赖
├─ run_all.py                # 一键运行脚本
├─ __init__.py
│
├─ aqi_scraper               # AQI 数据爬取模块
│   ├─ scraper.py
│   └─ __init__.py
│
├─ aqi_analysis              # 数据分析模块
│   ├─ analysis.py
│   └─ __init__.py
│
├─ aqi_app                   # 数据可视化应用
│   └─ app.py
│
├─ data                      # AQI 原始数据（CSV 文件）
│
└─ .idea                     # IDE 配置文件（可忽略）
````

---

## 🧱 技术栈

### 数据爬取

* Python
* Requests
* WAQI API

### 数据分析

* Pandas
* NumPy（隐式）

### 数据可视化

* Streamlit
* Plotly Express

---

## 🌐 数据来源

* **World Air Quality Index (WAQI)**
* 官方 API：[https://aqicn.org/api/](https://aqicn.org/api/)

数据指标：

* PM2.5 日均值（用于表示 AQI）

---

## 🚀 运行环境要求

* Python ≥ 3.9
* 已安装 Streamlit
* 可访问外网（调用 WAQI API）

---

## 📦 安装依赖

建议使用虚拟环境：

```bash
pip install -r requirements.txt
```

---

## 🔑 配置 API Token

项目通过环境变量 `WAQI_API_TOKEN` 读取你的 WAQI API Token，无需修改源码：

```bash
# Windows (PowerShell)
$env:WAQI_API_TOKEN = "你的_API_Token"

# macOS / Linux
export WAQI_API_TOKEN="你的_API_Token"
```

也可以直接修改 `aqi_scraper/scraper.py`，把占位符替换成你自己的 Token：

```python
API_TOKEN = os.environ.get("WAQI_API_TOKEN", "你的_API_Token")
```

⚠️ **注意：**

* 请勿将真实 Token 提交至公开仓库
* Token 可在 WAQI 官网免费申请

---

## ▶️ 一键运行项目（推荐）

在项目根目录执行：

```bash
python run_all.py
```

该命令将自动完成：

1. 抓取所有城市 AQI 数据
2. 保存 CSV 到 `data/` 目录
3. 启动 Streamlit 可视化应用

---

## 🧪 单独运行模块

### 1️⃣ 仅抓取 AQI 数据

```bash
python aqi_scraper/scraper.py
```

---

### 2️⃣ 启动数据分析可视化界面

```bash
streamlit run aqi_app/app.py
```

---

## 📊 Streamlit 功能说明

启动后浏览器将自动打开页面：

```
http://localhost:8501
```

### 可选分析模式

#### 🔹 单城市趋势

* 选择任意城市
* 展示近一个月 AQI 变化折线图

#### 🔹 多城市对比

* 输入指定月份（如 `2025-12`)
* 展示 AQI 最优前 20 城市柱状图

#### 🔹 任意 2 城市对比

* 选择两个城市
* 对比其 AQI 变化趋势

---

## 📁 数据文件说明

`data/` 目录下文件格式：

```text
beijing.csv
shanghai.csv
guangzhou.csv
...
```

CSV 文件字段：

| 字段名  | 说明         |
| ---- | ---------- |
| date | 日期         |
| AQI  | 当日 AQI 平均值 |

---

## ⚠️ 常见问题

### 1️⃣ 抓取失败？

* 检查 API Token 是否有效
* 网络是否可访问 waqi.info
* 是否触发 API 调用频率限制

---

### 2️⃣ Streamlit 启动报错？

* 确认已安装 streamlit
* 确认在项目根目录运行
* Python 版本 ≥ 3.9

---

## 🔮 可扩展方向（课程设计加分）

* 📈 AQI 与气象数据联合分析
* 💾 数据库存储（MySQL / SQLite）
* 🗺️ 地图可视化（中国 AQI 热力图）
* ⏳ 长期历史数据采集
* 🔄 定时爬虫（定时任务）

---

## 👨‍💻 作者信息

* 作者：焦文韬
* 时间：2025 年 12 月
* 用途：数据采集与分析课程设计 / Python 综合实验

---

## 📜 License

本项目仅用于学习与教学目的，数据来源归 WAQI 官方所有，请遵守其 API 使用条款。

```
```
