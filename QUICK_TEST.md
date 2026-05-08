# PDSA智能体 - 快速测试指南

## 快速启动（3步）

### 1. 运行启动脚本

```bash
cd pdsa-agent
./start.sh
```

### 2. 等待应用启动

应用会在浏览器自动打开：http://localhost:8501

### 3. 开始使用

- 勾选左侧的"使用模拟API（无需配置）"
- 填写客户信息
- 点击"生成解决方案"
- 查看生成的方案并导出PPT

---

## 手动启动（如果脚本失败）

### 安装依赖

```bash
cd pdsa-agent
python3 -m pip install streamlit requests python-pptx
```

### 启动应用

```bash
streamlit run app.py
```

---

## 功能测试清单

### 基础功能测试

- [ ] 应用正常启动
- [ ] 侧边栏显示完整
- [ ] 可以输入客户信息
- [ ] 点击"生成解决方案"能生成内容
- [ ] 解决方案在"解决方案"标签页正常显示
- [ ] 点击"导出PPT"能生成PPT文件
- [ ] PPT文件可以下载

### 对话功能测试

- [ ] 在"智能对话"标签页可以发送消息
- [ ] AI能正常回复
- [ ] 历史消息能正常显示

### 模拟API测试

- [ ] 使用模拟API时能正常生成方案
- [ ] 方案内容完整，包含6个部分

### 真实API测试（可选）

- [ ] 配置文心API密钥后，关闭"使用模拟API"
- [ ] 能正常调用文心一言API
- [ ] 生成效果比模拟API更好

---

## 常见问题

### Q: 启动失败怎么办？

A: 尝试以下步骤：
1. 确认Python版本 >= 3.9
2. 手动安装依赖：`pip install streamlit requests python-pptx`
3. 检查端口8501是否被占用

### Q: PPT无法生成？

A: 检查以下几点：
1. 先点击"生成解决方案"
2. 确认解决方案已生成
3. 检查outputs目录权限

### Q: 想用真实的AI怎么办？

A:
1. 申请文心API密钥
2. 编辑config.py，填入API_KEY和SECRET_KEY
3. 取消勾选"使用模拟API"

---

## 千帆平台部署指南

### 1. 打包项目

```bash
cd pdsa-agent
tar -czf pdsa-agent.tar.gz \n  app.py config.py ernie_api.py ppt_generator.py \n  requirements.txt README.md data/ templates/ static/
```

### 2. 上传到千帆平台

1. 登录千帆控制台
2. 创建新的应用
3. 上传pdsa-agent.tar.gz
4. 配置环境变量（API密钥）

### 3. 配置启动命令

```bash
python3 -m streamlit run app.py --server.port 8080 --server.address 0.0.0.0
```

### 4. 访问应用

通过千帆平台提供的外网访问地址访问应用

---

## 项目文件说明

```
pdsa-agent/
├── app.py                 # 主应用（入口文件）
├── config.py             # 配置文件
├── ernie_api.py          # AI API封装（文心一言/文心一格）
├── ppt_generator.py      # PPT生成器
├── requirements.txt      # 依赖包列表
├── start.sh             # 一键启动脚本
├── README.md             # 详细文档
├── QUICK_TEST.md         # 本文件
├── data/                 # 知识库数据
│   ├── products.json     # 产品库
│   ├── cases.json        # 案例库
│   └── solution_templates.json  # 模板库
├── templates/            # PPT模板（预留）
├── static/               # 静态资源（预留）
├── venv/                # Python虚拟环境
└── outputs/             # 输出文件（自动生成）
```

---

## 下一步优化方向

1. **AI能力增强**
   - [ ] 集成文心一格实现真实的架构图生成
   - [ ] 优化Prompt提升方案质量
   - [ ] 增加多轮对话能力

2. **功能扩展**
   - [ ] 添加方案评分功能
   - [ ] 支持方案版本管理
   - [ ] 添加方案对比功能

3. **UI/UX优化**
   - [ ] 美化界面样式
   - [ ] 添加加载动画
   - [ ] 优化移动端适配

4. **知识库完善**
   - [ ] 添加更多行业案例
   - [ ] 丰富产品能力库
   - [ ] 优化方案模板

---

## 技术支持

遇到问题可以：
1. 查看README.md详细文档
2. 检查app.py中的注释
3. 联系项目开发者

---

**快速开始，现在就运行 `./start.sh` 吧！**