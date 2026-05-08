#!/bin/bash
# PDSA智能体启动脚本

echo "========================================="
echo "  PDSA智能体 - 启动脚本"
echo "========================================="
echo ""

# 检查Python环境
if ! command -v python3 &> /dev/null; then
    echo "❌ 错误：未找到Python3"
    echo "请先安装Python 3.9或更高版本"
    exit 1
fi

echo "✅ Python版本: $(python3 --version)"
echo ""

# 进入项目目录
cd "$(dirname "$0")"

# 检查是否安装了依赖
echo "检查依赖包..."
python3 -c "import streamlit" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "⚠️  依赖包未安装，正在安装..."
    echo "这可能需要几分钟时间..."
    echo ""

    # 尝试使用pip安装
    python3 -m pip install --upgrade pip 2>/dev/null
    python3 -m pip install streamlit requests python-pptx openai langchain beautifulsoup4

    if [ $? -eq 0 ]; then
        echo "✅ 依赖包安装成功"
    else
        echo "❌ 依赖包安装失败"
        echo "请手动运行: pip install -r requirements.txt"
        exit 1
    fi
else
    echo "✅ 依赖包已安装"
fi

echo ""
echo "========================================="
echo "  启动应用..."
echo "========================================="
echo ""
echo "应用将在浏览器中打开: http://localhost:8501"
echo ""
echo "提示："
echo "  - 使用 Ctrl+C 停止应用"
echo "  - 首次使用请勾选'使用模拟API'（无需配置）"
echo ""

# 启动Streamlit应用
python3 -m streamlit run app.py --server.headless true