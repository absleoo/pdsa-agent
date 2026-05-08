# 🎉 PDSA智能体 - 已为您准备好可分享的链接！

## ⚡ 最快获得分享链接（5 分钟）

### 选择 1：Streamlit Cloud（最简单，推荐）

```bash
cd pdsa-agent
./quick_deploy.sh
```

然后按照提示：
1. 访问 https://github.com/new 创建仓库
2. 推送代码到 GitHub
3. 访问 https://share.streamlit.io/ 部署
4. **获得可分享的链接！**

**5 分钟后，你就能获得类似这样的链接：**
```
https://username-pdsa-agent-app.streamlit.app/
```

---

## 📋 详细步骤说明

### 第 1 步：创建 GitHub 仓库

1. 打开浏览器，访问：https://github.com/new
2. 填写：
   - **Repository name**: `pdsa-agent`
   - **Public/Private**: 都可以
   - **Add a README file**: 不要勾选
3. 点击 **Create repository**

### 第 2 步：推送代码

打开终端，执行：

```bash
cd pdsa-agent
git init
git add app_cloud.py requirements_cloud.txt
git commit -m "Initial commit: PDSA智能体"
git branch -M main
git remote add origin https://github.com/你的用户名/pdsa-agent.git
git push -u origin main
```

如果提示需要输入密码，输入你的 GitHub token 或密码。

### 第 3 步：部署到 Streamlit Cloud

1. 访问：https://share.streamlit.io/
2. 点击 **New app**
3. 选择：
   - Repository: `你的用户名/pdsa-agent`
   - Branch: `main`
   - Main file: `app_cloud.py`
4. 点击 **Deploy**

### 第 4 步：等待并获取链接

- 等待 2-3 分钟
- 部署完成后会显示链接
- 链接格式：`https://你的用户名-pdsa-agent-app.streamlit.app/`
- **复制这个链接，分享给任何人！**

---

## 🎯 其他部署方式

### 方式 2：Render（免费）

查看详细步骤：`cat DEPLOY_TO_CLOUD.md`

### 方式 3：千帆平台（厂内）

适合厂内正式部署，需要申请千帆平台账号。

---

## ✨ 部署成功后的效果

### 用户可以直接在浏览器中：
1. 填写客户信息（行业、规模、痛点等）
2. 点击"生成解决方案"
3. 查看完整的客户解决方案
4. 下载文本方案
5. 下载 PPT 大纲

### 无需任何安装：
- ❌ 不需要安装 Python
- ❌ 不需要安装依赖包
- ❌ 不需要配置环境
- ✅ 只需要一个浏览器链接

---

## 📞 需要帮助？

- 快速部署指南：`cat GET_SHARE_LINK.md`
- 详细部署指南：`cat DEPLOY_TO_CLOUD.md`
- Streamlit 官方文档：https://docs.streamlit.io/streamlit-cloud

---

**🚀 立即开始：`cd pdsa-agent && ./quick_deploy.sh`**

**5 分钟后，你就能获得可分享的链接！** 🎉