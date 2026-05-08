# 千帆平台部署配置

## 基础镜像
FROM python:3.9-slim

# 设置工作目录
WORKDIR /app

# 安装系统依赖
RUN apt-get update && apt-get install -y \n    gcc \n    && rm -rf /var/lib/apt/lists/*

# 复制依赖文件
COPY requirements.txt .

# 安装Python依赖
RUN pip install --no-cache-dir -r requirements.txt

# 复制应用代码
COPY app.py .
COPY config.py .
COPY ernie_api.py .
COPY ppt_generator.py .
COPY data/ ./data/
COPY templates/ ./templates/
COPY static/ ./static/

# 创建输出目录
RUN mkdir -p outputs

# 暴露端口
EXPOSE 8501

# 环境变量
ENV STREAMLIT_SERVER_PORT=8501
ENV STREAMLIT_SERVER_ADDRESS=0.0.0.0
ENV PYTHONUNBUFFERED=1

# 启动命令
CMD ["streamlit", "run", "app.py"]