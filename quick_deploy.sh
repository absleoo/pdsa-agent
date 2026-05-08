#!/bin/bash
# 一键部署到 Streamlit Cloud 的完整脚本

echo "========================================="
echo "  PDSA智能体 - 一键部署到云端"
echo "========================================="
echo ""

# 检查 Git
if ! command -v git &> /dev/null; then
    echo "❌ 错误：未找到 Git"
    echo "请先安装 Git: https://git-scm.com/downloads"
    exit 1
fi

echo "✅ Git 版本: $(git --version)"
echo ""

# 检查是否在项目目录
if [ ! -f "app_cloud.py" ]; then
    echo "❌ 错误：未找到 app_cloud.py"
    echo "请确保在 pdsa-agent 目录中运行此脚本"
    exit 1
fi

# 初始化 Git
if [ ! -d ".git" ]; then
    echo "初始化 Git 仓库..."
    git init
    git add .
    git commit -m "Initial commit: PDSA智能体"
    git branch -M main
    echo "✅ Git 仓库初始化完成"
else
    echo "✅ Git 仓库已存在"
fi

echo ""
echo "========================================="
echo "  接下来的步骤："
echo "========================================="
echo ""
echo "1. 在 GitHub 上创建新仓库"
echo "   访问: https://github.com/new"
echo "   仓库名称: pdsa-agent"
echo "   （不要添加 README 或 .gitignore）"
echo ""
echo "2. 推送代码到 GitHub"
echo "   运行以下命令（替换为你的用户名）："
echo ""
echo "   git remote add origin https://github.com/你的用户名/pdsa-agent.git"
echo "   git push -u origin main"
echo ""
echo "3. 部署到 Streamlit Cloud"
echo "   访问: https://share.streamlit.io/"
echo "   点击 'New app'"
echo "   选择你的仓库"
echo "   Main file: app_cloud.py"
echo "   点击 'Deploy'"
echo ""
echo "4. 等待部署完成（约 2-5 分钟）"
echo "   部署成功后会获得可分享的链接"
echo ""
echo "========================================="
echo "  需要帮助？"
echo "========================================="
echo "查看完整指南: cat DEPLOY_TO_CLOUD.md"
echo ""

# 询问是否要打开 GitHub 创建页面
read -p "是否打开 GitHub 创建新仓库？(y/n): " open_github

if [ "$open_github" = "y" ] || [ "$open_github" = "Y" ]; then
    if command -v open &> /dev/null; then
        open "https://github.com/new"
    elif command -v xdg-open &> /dev/null; then
        xdg-open "https://github.com/new"
    else
        echo "请手动访问: https://github.com/new"
    fi
fi

echo ""
echo "✅ 准备工作完成！按照上面的步骤操作即可。"