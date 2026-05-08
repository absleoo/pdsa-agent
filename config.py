"""
PDSA智能体 - 配置文件
"""

import os

# 文心API配置（需要从千帆平台获取）
ERNIE_API_KEY = os.getenv("ERNIE_API_KEY", "your_api_key_here")
ERNIE_SECRET_KEY = os.getenv("ERNIE_SECRET_KEY", "your_secret_key_here")

# 文心一格配置（可选，用于架构图生成）
ERNIE_VILG_API_KEY = os.getenv("ERNIE_VILG_API_KEY", "your_vilg_api_key_here")

# 应用配置
APP_NAME = "PDSA智能体"
APP_VERSION = "v0.1.0"

# 数据路径
DATA_DIR = "data"
TEMPLATES_DIR = "templates"
STATIC_DIR = "static"

# 输出配置
OUTPUT_DIR = "outputs"
MAX_TOKENS = 4000
TEMPERATURE = 0.7

# 知识库配置
KNOWLEDGE_BASE = {
    "products": "data/products.json",
    "cases": "data/cases.json",
    "templates": "data/solution_templates.json"
}