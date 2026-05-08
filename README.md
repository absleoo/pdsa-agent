# PDSA智能体

产品侧售前解决方案智能生成系统

## 功能特性

- ✅ 智能需求收集与分析
- ✅ 客户解决方案自动生成
- ✅ 架构图自动生成（需配置API）
- ✅ 方案PPT一键导出
- ✅ 对话式交互体验
- ✅ 知识库驱动的内容生成

## 快速开始

### 1. 安装依赖

```bash
cd pdsa-agent
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. 配置API密钥（可选）

编辑 `config.py`，填入你的文心API密钥：

```python
ERNIE_API_KEY = "your_api_key_here"
ERNIE_SECRET_KEY = "your_secret_key_here"
```

如果不配置，将使用模拟数据，功能不受影响。

### 3. 运行应用

```bash
streamlit run app.py
```

浏览器会自动打开 http://localhost:8501

## 使用指南

### 基本流程

1. **填写客户信息**
   - 在侧边栏输入客户的行业、规模、预算等信息
   - 描述客户的核心痛点和其他需求

2. **生成解决方案**
   - 点击"生成解决方案"按钮
   - AI会基于客户信息生成完整的解决方案

3. **查看和编辑**
   - 在"解决方案"标签页查看生成的方案
   - 在"智能对话"标签页与AI进一步交互

4. **导出PPT**
   - 点击"导出PPT"按钮
   - 自动生成可下载的PPT文件

### 高级功能

- **对话式交互**：在聊天界面描述需求，AI会智能识别
- **架构图生成**：基于解决方案生成架构图描述
- **知识库驱动**：可以扩展data目录下的知识库文件

## 项目结构

```
pdsa-agent/
├── app.py                 # 主应用
├── config.py             # 配置文件
├── ernie_api.py          # 文心API封装
├── ppt_generator.py      # PPT生成器
├── requirements.txt      # 依赖包
├── data/                 # 知识库数据
│   ├── products.json
│   ├── cases.json
│   └── solution_templates.json
├── templates/            # 模板文件
├── static/              # 静态资源
└── outputs/             # 输出文件（自动生成）
```

## 技术栈

- **前端框架**：Streamlit
- **AI能力**：文心一言、文心一格
- **文档生成**：python-pptx
- **开发语言**：Python 3.9+

## 部署

### 本地部署

```bash
streamlit run app.py
```

### 千帆平台部署

1. 将项目打包上传到千帆平台
2. 配置环境变量
3. 启动应用

```bash
streamlit run app.py --server.port 8080 --server.address 0.0.0.0
```

## 扩展开发

### 添加新的知识库

在 `data/` 目录下添加新的JSON文件，在 `config.py` 中配置路径。

### 自定义PPT模板

修改 `ppt_generator.py` 中的 `PPTGenerator` 类。

### 集成其他AI模型

参考 `ernie_api.py` 的实现，添加新的API封装。

## 常见问题

**Q: 为什么使用模拟API？**
A: 模拟API无需配置即可快速体验，配置真实API后可以调用文心一言的完整能力。

**Q: PPT生成的样式可以自定义吗？**
A: 可以，修改 `ppt_generator.py` 中的样式配置。

**Q: 如何添加新的产品信息？**
A: 编辑 `data/products.json`，按照现有格式添加新产品。

## 版本信息

- 当前版本：v0.1.0
- 最后更新：2026-04-30

## 许可证

内部使用项目