# 🚀 立即获得分享链接 - 3种方式

## ⚡ 方式1：Streamlit Cloud（最简单，推荐）

### 为什么选择 Streamlit Cloud？
- ✅ 完全免费
- ✅ 专为 Streamlit 设计
- ✅ 自动处理依赖
- ✅ 部署只需 2-5 分钟
- ✅ 提供公网访问链接
- ✅ 无需服务器维护

### 5 分钟快速部署

#### 第 1 步：创建 GitHub 仓库（1 分钟）
1. 访问：https://github.com/new
2. 填写：
   - Repository name: `pdsa-agent`
   - 选择 Public 或 Private 都可以
   - 勾选 "Add a README file"：不要勾选
3. 点击 "Create repository"

#### 第 2 步：推送代码（1 分钟）

```bash
cd pdsa-agent
./quick_deploy.sh
```

或者手动执行：

```bash
git init
git add app_cloud.py requirements_cloud.txt DEPLOY_TO_CLOUD.md
git commit -m "Initial commit: PDSA智能体"
git branch -M main
git remote add origin https://github.com/你的用户名/pdsa-agent.git
git push -u origin main
```

#### 第 3 步：部署到 Streamlit Cloud（2-3 分钟）
1. 访问：https://share.streamlit.io/
2. 点击 "New app"
3. 填写：
   - Repository: 选择 `你的用户名/pdsa-agent`
   - Branch: `main`
   - Main file: `app_cloud.py`（重要！选择简化版）
4. 点击 "Deploy"

#### 第 4 步：获得链接（1 分钟）
- 等待 2-3 分钟，部署完成
- 链接格式：`https://你的用户名-pdsa-agent-app.streamlit.app/`
- **复制这个链接，分享给任何人即可使用！**

### 分享链接示例
```
https://username-pdsa-agent-app.streamlit.app/
```

---

## ☁️ 方式2：Render（免费）

### 部署步骤

#### 第 1 步：准备 GitHub 仓库
同方式 1

#### 第 2 步：部署到 Render
1. 访问：https://render.com/
2. 注册/登录
3. 点击 "New +"
4. 选择 "Web Service"
5. 连接你的 GitHub 仓库 `pdsa-agent`
6. 配置：
   - Name: `pdsa-agent`
   - Region: Singapore（或其他）
   - Runtime: `Python 3`
   - Build Command: `pip install -r requirements_cloud.txt`
   - Start Command: `streamlit run app_cloud.py --server.port $PORT --server.address 0.0.0.0`
7. 点击 "Create Web Service"

#### 第 3 步：获得链接
- 部署完成后，Render 会提供 URL
- 链接格式：`https://pdsa-agent.onrender.com/`
- **直接分享这个 URL**

---

## 🏢 方式3：千帆平台（厂内推荐）

### 部署步骤

#### 第 1 步：打包应用
```bash
cd pdsa-agent
tar -czf pdsa-agent.tar.gz app_cloud.py requirements_cloud.txt
```

#### 第 2 步：上传到千帆
1. 登录千帆控制台：https://console.bce.baidu.com/qianfan/
2. 创建新应用
3. 上传 `pdsa-agent.tar.gz`
4. 配置：
   - 启动命令：`streamlit run app_cloud.py --server.port 8080`
   - 环境变量（可选）：
     - ERNIE_API_KEY: your_api_key
     - ERNIE_SECRET_KEY: your_secret_key
5. 点击部署

#### 第 3 步：获得链接
- 千帆平台会提供外网访问地址
- **分享这个地址给用户**

---

## 📊 三种方式对比

| 特性 | Streamlit Cloud | Render | 千帆平台 |
|------|----------------|--------|---------|
| **免费** | ✅ 是 | ✅ 是（有额度） | ⚠️ 可能收费 |
| **部署时间** | 2-5 分钟 | 3-5 分钟 | 5-10 分钟 |
| **稳定性** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **易用性** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ |
| **厂内支持** | ❌ | ❌ | ✅ |
| **推荐度** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ |

---

## ⚡ 推荐选择

### 场景 1：快速分享给同事/客户
**选择：Streamlit Cloud**
- 5 分钟搞定
- 免费且稳定
- 适合临时分享

### 场景 2：长期稳定运行
**选择：千帆平台**
- 厂内稳定
- 有技术支持
- 适合正式项目

### 场景 3：需要多种语言支持
**选择：Render**
- 支持多种语言
- 配置灵活
- 适合复杂项目

---

## 🔧 常见问题

### Q1：Git 推送失败，提示需要认证？

```bash
# 方式1：使用 HTTPS（需要输入密码）
git remote set-url origin https://github.com/你的用户名/pdsa-agent.git
git push -u origin main
# 系统会提示输入账号密码

# 方式2：使用 SSH（需要配置 SSH key）
git remote set-url origin git@github.com:你的用户名/pdsa-agent.git
git push -u origin main
```

### Q2：Streamlit Cloud 部署失败？

检查：
- ✅ `app_cloud.py` 文件存在
- ✅ `requirements_cloud.txt` 文件存在
- ✅ GitHub 仓库已推送成功
- ✅ 在 Streamlit Cloud 中选择了 `app_cloud.py` 作为 Main file

### Q3：部署后显示 "Unable to connect"？

等待 2-3 分钟，Streamlit Cloud 需要时间：
1. 拉取代码
2. 安装依赖
3. 启动应用

### Q4：如何修改应用后重新部署？

```bash
# 1. 修改代码
vim app_cloud.py

# 2. 提交并推送
git add .
git commit -m "Update: 功能更新"
git push

# 3. Streamlit Cloud 会自动检测并重新部署
```

---

## 🎉 部署成功后

### 测试链接
1. 在浏览器中打开你的链接
2. 测试功能：
   - 填写客户信息
   - 生成解决方案
   - 下载文本方案
   - 下载 PPT 大纲

### 分享链接
- 复制链接
- 发送给同事/客户
- 他们在浏览器中打开即可使用，无需安装任何软件

### 更新应用
- 修改代码
- 推送到 GitHub
- Streamlit Cloud 自动重新部署
- 用户下次访问就是新版本

---

## 📞 需要帮助？

- **Streamlit 文档**: https://docs.streamlit.io/streamlit-cloud
- **GitHub 文档**: https://docs.github.com/
- **查看详细指南**: cat DEPLOY_TO_CLOUD.md

---

**⚡ 推荐：立即使用 Streamlit Cloud，5 分钟获得分享链接！** 🚀