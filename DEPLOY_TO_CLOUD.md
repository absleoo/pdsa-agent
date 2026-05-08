# 快速部署到云端 - 获取分享链接

## 🚀 最快方式：Streamlit Cloud（推荐，免费）

### 步骤 1：准备代码

```bash
cd pdsa-agent
```

### 步骤 2：创建 GitHub 仓库

1. 访问：https://github.com/new
2. 仓库名称：`pdsa-agent`
3. 设置为 Public 或 Private 都可以
4. 不要初始化 README
5. 点击 "Create repository"

### 步骤 3：推送代码到 GitHub

```bash
# 初始化 Git
git init

# 添加所有文件
git add .

# 提交
git commit -m "Initial commit: PDSA智能体"

# 重命名分支为 main
git branch -M main

# 添加远程仓库（替换为你的GitHub用户名）
git remote add origin https://github.com/你的用户名/pdsa-agent.git

# 推送代码
git push -u origin main
```

### 步骤 4：部署到 Streamlit Cloud

1. 访问：https://share.streamlit.io/
2. 点击 "New app"
3. 选择你的仓库 `pdsa-agent`
4. 选择分支 `main`
5. Main file 选择：`app_cloud.py`（简化版，无需复杂依赖）
6. 点击 "Deploy"

### 步骤 5：等待部署完成

- 部署时间：约 2-5 分钟
- 部署成功后会显示链接
- 链接格式：`https://你的用户名-pdsa-agent-app.streamlit.app/`

### 步骤 6：分享链接

- 复制部署成功后的链接
- 分享给任何人即可使用
- 无需安装任何软件

---

## 🎯 备选方案：Render（免费）

### 步骤 1：准备代码

```bash
cd pdsa-agent
```

### 步骤 2：创建 GitHub 仓库

同上 Streamlit Cloud 步骤

### 步骤 3：推送代码到 GitHub

同上 Streamlit Cloud 步骤

### 步骤 4：部署到 Render

1. 访问：https://render.com/
2. 注册/登录账号
3. 点击 "New +"
4. 选择 "Web Service"
5. 连接你的 GitHub 仓库
6. 配置：
   - Name: `pdsa-agent`
   - Runtime: `Python 3`
   - Build Command: `pip install -r requirements_cloud.txt`
   - Start Command: `streamlit run app_cloud.py --server.port $PORT --server.address 0.0.0.0`
7. 点击 "Create Web Service"

### 步骤 5：等待部署完成

- 部署时间：约 3-5 分钟
- 部署成功后会显示公网 URL
- 可以直接分享这个 URL

---

## ☁️ 备选方案：千帆平台（厂内推荐）

### 步骤 1：打包应用

```bash
cd pdsa-agent
tar -czf pdsa-agent.tar.gz app_cloud.py requirements_cloud.txt
```

### 步骤 2：上传到千帆平台

1. 登录千帆控制台
2. 创建新的应用
3. 上传 `pdsa-agent.tar.gz`
4. 配置启动命令：`streamlit run app_cloud.py --server.port 8080`
5. 点击部署

### 步骤 3：获取访问地址

部署成功后，千帆平台会提供外网访问地址

---

## 📱 快速体验链接（临时）

如果不想部署，可以先用这个在线体验：

**Streamlit Share Demo**
- 访问：https://share.streamlit.io/
- 查看示例应用，了解功能

---

## ⚡ 推荐选择

| 方案 | 优点 | 缺点 | 推荐度 |
|------|------|------|--------|
| **Streamlit Cloud** | 免费、简单、专门为Streamlit设计 | 需要GitHub | ⭐⭐⭐⭐⭐ |
| **Render** | 免费、支持多种应用 | 配置稍复杂 | ⭐⭐⭐⭐ |
| **千帆平台** | 厂内、稳定、安全 | 需要申请账号 | ⭐⭐⭐⭐⭐（厂内） |

---

## 🔧 故障排除

### 问题 1：Git 推送失败

```bash
# 如果提示需要认证
git remote set-url origin https://github.com/你的用户名/pdsa-agent.git
git push -u origin main
# 系统会提示输入GitHub账号密码
```

### 问题 2：Streamlit Cloud 部署失败

检查：
- `requirements_cloud.txt` 文件是否存在
- `app_cloud.py` 文件是否存在
- 仓库是否公开（Private也可以，但需要授权）

### 问题 3：部署后无法访问

等待 2-3 分钟，Streamlit Cloud 需要时间初始化

---

## 📞 获取帮助

- Streamlit Cloud 文档：https://docs.streamlit.io/streamlit-cloud
- Render 文档：https://render.com/docs
- 千帆平台文档：内部文档

---

**最快获得分享链接的方法：使用 Streamlit Cloud，5 分钟内完成！** 🚀