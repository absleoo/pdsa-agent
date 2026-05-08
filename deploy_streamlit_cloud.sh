#!/bin/bash
# Streamlit Cloud 部署脚本

echo "========================================="
echo "  Streamlit Cloud 部署指南"
echo "========================================="
echo ""

echo "Streamlit Cloud 是免费的云部署平台，"
echo "只需上传代码到 GitHub 即可自动部署。"
echo ""

echo "步骤 1：创建 GitHub 仓库"
echo "  1. 访问 https://github.com/new"
echo "  2. 创建新仓库，命名为 'pdsa-agent'"
echo "  3. 不要添加 README、.gitignore"
echo ""

echo "步骤 2：初始化 Git 并推送代码"
echo "  cd pdsa-agent"
echo "  git init"
echo "  git add ."
echo '  git commit -m "Initial commit: PDSA智能体"'
echo "  git branch -M main"
echo "  git remote add origin https://github.com/你的用户名/pdsa-agent.git"
echo "  git push -u origin main"
echo ""

echo "步骤 3：部署到 Streamlit Cloud"
echo "  1. 访问 https://share.streamlit.io/"
echo "  2. 点击 'New app'"
echo "  3. 选择你的仓库 'pdsa-agent'"
echo "  4. Main file 选择: app.py"
echo "  5. 点击 'Deploy'"
echo ""

echo "步骤 4：等待部署完成（约 2-5 分钟）"
echo "  部署完成后会获得一个可分享的链接"
echo "  格式: https://你的用户名-pdsa-agent-app.streamlit.app/"
echo ""

echo "========================================="
echo "  部署完成！"
echo "========================================="
echo ""

echo "注意事项："
echo "  • Streamlit Cloud 是免费的"
echo "  • 支持 Python 3.9+"
echo "  • 自动处理依赖安装"
echo "  • 提供公网访问链接"
echo ""

echo "如果需要使用真实的文心API："
echo "  1. 在 Streamlit Cloud 设置中添加 Secret"
echo "  2. 添加环境变量："
echo "     - ERNIE_API_KEY"
echo "     - ERNIE_SECRET_KEY"
echo ""