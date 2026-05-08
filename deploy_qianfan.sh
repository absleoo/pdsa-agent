#!/bin/bash
# 千帆平台部署脚本

echo "========================================="
echo "  千帆平台部署脚本"
echo "========================================="
echo ""

# 配置变量
APP_NAME="pdsa-agent"
VERSION="0.1.0"
IMAGE_NAME="${APP_NAME}:${VERSION}"

# 检查Docker是否安装
if ! command -v docker &> /dev/null; then
    echo "❌ 错误：未找到Docker"
    echo "请先安装Docker"
    exit 1
fi

echo "✅ Docker版本: $(docker --version)"
echo ""

# 构建Docker镜像
echo "========================================="
echo "  构建Docker镜像..."
echo "========================================="
echo ""

docker build -t $IMAGE_NAME .

if [ $? -eq 0 ]; then
    echo "✅ Docker镜像构建成功: $IMAGE_NAME"
else
    echo "❌ Docker镜像构建失败"
    exit 1
fi

echo ""

# 保存Docker镜像
echo "========================================="
echo "  保存Docker镜像..."
echo "========================================="
echo ""

docker save $IMAGE_NAME -o ${APP_NAME}.tar

if [ $? -eq 0 ]; then
    echo "✅ Docker镜像保存成功: ${APP_NAME}.tar"
else
    echo "❌ Docker镜像保存失败"
    exit 1
fi

echo ""
echo "========================================="
echo "  部署完成！"
echo "========================================="
echo ""
echo "下一步："
echo "1. 登录千帆平台"
echo "2. 上传 ${APP_NAME}.tar 到千帆"
echo "3. 配置环境变量（API密钥）"
echo "4. 启动应用"
echo ""
echo "镜像名称: $IMAGE_NAME"
echo "镜像大小: $(du -h ${APP_NAME}.tar | cut -f1)"
echo ""