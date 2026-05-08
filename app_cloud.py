"""
PDSA智能体 - 简化版（无需安装依赖）
直接在浏览器中运行
"""

# Streamlit Cloud 会自动处理依赖
import streamlit as st
import json
import os
from datetime import datetime

# 创建输出目录
os.makedirs("outputs", exist_ok=True)

# 模拟数据（简化版，无需外部文件）
MOCK_KNOWLEDGE = {
    "products": [
        {"name": "智能业务平台", "category": "业务管理"},
        {"name": "数据分析引擎", "category": "数据分析"},
        {"name": "客户服务系统", "category": "客户服务"}
    ],
    "cases": [
        {"industry": "金融", "result": "运营效率提升50%"},
        {"industry": "制造", "result": "生产效率提升35%"},
        {"industry": "零售", "result": "客户满意度提升40%"}
    ]
}

# 模拟方案生成器（无需API）
def generate_mock_solution(customer_info):
    """生成模拟解决方案"""

    industry = customer_info.get("industry", "未知")
    size = customer_info.get("size", "未知")
    pain_points = customer_info.get("pain_points", "未提供")

    solution = f"""
# {industry}企业解决方案

## 1. 客户需求分析

基于您提供的信息，我们了解到贵公司是一家{size}，主要面临以下挑战：
- {pain_points}
- 数字化转型需求迫切
- 需要提升业务效率

## 2. 解决方案概述

我们建议采用"智能业务平台"解决方案，通过云计算、大数据和人工智能技术，
构建端到端的数字化业务体系。

**核心价值：**
- 运营效率提升 40%+
- 决策成本降低 30%+
- 客户满意度提升 25%+

## 3. 核心功能设计

### 3.1 业务管理模块
- 业务流程自动化
- 智能审批系统
- 任务协同平台

### 3.2 数据分析模块
- 实时数据看板
- 智能预测分析
- 自定义报表生成

### 3.3 客户服务模块
- 智能客服系统
- 客户画像分析
- 精准营销工具

## 4. 技术架构建议

### 4.1 云端架构
- 采用混合云部署模式
- 弹性伸缩，按需扩容
- 高可用架构设计

### 4.2 数据架构
- 数据湖存储
- 实时计算引擎
- AI模型服务

### 4.3 安全架构
- 多层安全防护
- 数据加密传输
- 访问权限控制

## 5. 实施路径规划

### 阶段一：基础建设（1-2个月）
- 需求细化与方案设计
- 系统部署与环境搭建
- 数据迁移与清洗

### 阶段二：核心功能（2-3个月）
- 业务管理模块上线
- 数据分析模块上线
- 用户培训与推广

### 阶段三：全面推广（1-2个月）
- 客户服务模块上线
- 系统优化与调优
- 全面推广运营

## 6. 预期价值

### 6.1 业务价值
- 运营效率提升 40%+
- 决策成本降低 30%+
- 客户满意度提升 25%+

### 6.2 经济价值
- 年度成本节省约 ¥500万
- 收入增长预期 15-20%
- ROI 预期 300%+

### 6.3 战略价值
- 数字化转型基础扎实
- 业务创新能力提升
- 市场竞争力增强

---

**生成时间：** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**解决方案版本：** v1.0
"""

    return solution


def generate_ppt_text(customer_info, solution):
    """生成PPT文本内容（用于下载）"""

    ppt_content = f"""# {customer_info.get('industry', '客户')}解决方案

## 幻灯片 1：标题页
标题：{customer_info.get('industry', '客户企业')} 解决方案
副标题：PDSA智能产品侧售前解决方案

## 幻灯片 2：客户需求分析
- 行业：{customer_info.get('industry', '未知')}
- 企业规模：{customer_info.get('size', '未知')}
- 核心痛点：{customer_info.get('pain_points', '未知')}
- 预算范围：{customer_info.get('budget', '未知')}

## 幻灯片 3：解决方案概述
基于客户需求和行业最佳实践，提供端到端的数字化解决方案
通过云计算、大数据和人工智能技术，助力企业实现数字化转型

## 幻灯片 4：核心功能（左）
- 业务流程自动化
- 智能审批系统
- 任务协同平台
- 实时数据看板

## 幻灯片 4：核心功能（右）
- 智能预测分析
- 自定义报表生成
- 智能客服系统
- 客户画像分析

## 幻灯片 5：技术架构
- 混合云部署模式
- 数据湖存储架构
- 实时计算引擎
- 多层安全防护

## 幻灯片 6：实施路径
阶段一：基础建设（1-2个月）
阶段二：核心功能（2-3个月）
阶段三：全面推广（1-2个月）

## 幻灯片 7：预期价值
- 运营效率提升 40%+
- 决策成本降低 30%+
- 客户满意度提升 25%+
- 年度成本节省约 ¥500万
"""

    return ppt_content


# 初始化 session state
if "solution" not in st.session_state:
    st.session_state.solution = ""
if "customer_info" not in st.session_state:
    st.session_state.customer_info = {}

# 页面配置
st.set_page_config(
    page_title="PDSA智能体",
    page_icon="🤖",
    layout="wide"
)

# 主标题
st.title("🤖 PDSA智能体 - 客户解决方案生成器")
st.markdown("---")

# 布局：左侧表单，右侧预览
col1, col2 = st.columns([1, 2])

with col1:
    st.header("📝 客户信息")

    with st.form("customer_form"):
        industry = st.text_input("行业 *", value="金融")
        size = st.text_input("企业规模 *", value="大型企业")
        budget = st.text_input("预算范围", value="100-500万")
        pain_points = st.text_area("核心痛点 *", value="业务流程复杂，效率低下", height=100)
        other_info = st.text_area("其他需求", value="", height=80)

        submitted = st.form_submit_button("🚀 生成解决方案", use_container_width=True, type="primary")

        if submitted:
            customer_info = {
                "industry": industry,
                "size": size,
                "budget": budget,
                "pain_points": pain_points,
                "other": other_info
            }

            st.session_state.customer_info = customer_info
            st.session_state.solution = generate_mock_solution(customer_info)

            st.success("✅ 解决方案生成成功！")
            st.balloons()

    st.divider()

    # 下载按钮
    if st.session_state.solution:
        st.subheader("📥 下载方案")

        # 下载文本方案
        st.download_button(
            label="📄 下载文本方案",
            data=st.session_state.solution,
            file_name=f"解决方案_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            mime="text/plain",
            use_container_width=True
        )

        # 下载PPT大纲
        ppt_text = generate_ppt_text(st.session_state.customer_info, st.session_state.solution)
        st.download_button(
            label="📊 下载PPT大纲",
            data=ppt_text,
            file_name=f"PPT大纲_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            mime="text/plain",
            use_container_width=True
        )

with col2:
    st.header("📋 解决方案预览")

    if st.session_state.solution:
        st.markdown(st.session_state.solution)
    else:
        st.info("👈 请在左侧填写客户信息并点击'生成解决方案'按钮")

# 底部信息
st.divider()
st.caption("💡 提示：本应用基于Streamlit Cloud部署，无需安装即可使用")
st.caption("🚀 版本：v1.0 | 部署时间：2026-04-30")