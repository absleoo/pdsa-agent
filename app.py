"""
PDSA智能体 - 主应用
基于Streamlit构建的低代码AI应用
"""

import streamlit as st
import json
import os
from datetime import datetime
from typing import Dict, Any

# 导入自定义模块
from config import APP_NAME, APP_VERSION, OUTPUT_DIR, KNOWLEDGE_BASE
from ernie_api import ErnieBot, MockErnieBot
from ppt_generator import generate_solution_ppt

# 创建输出目录
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs("data", exist_ok=True)

# 初始化session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "customer_info" not in st.session_state:
    st.session_state.customer_info = {}
if "solution_content" not in st.session_state:
    st.session_state.solution_content = ""
if "ppt_generated" not in st.session_state:
    st.session_state.ppt_generated = False


def load_knowledge_base():
    """加载知识库数据"""
    knowledge = {}

    for key, filepath in KNOWLEDGE_BASE.items():
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                knowledge[key] = json.load(f)
        except FileNotFoundError:
            st.warning(f"知识库文件 {filepath} 不存在，将使用模拟数据")
            knowledge[key] = {}

    return knowledge


def init_llm():
    """初始化LLM"""
    use_mock = st.sidebar.checkbox("使用模拟API（无需配置）", value=True)

    if use_mock:
        return MockErnieBot()
    else:
        return ErnieBot()


def render_chat_message(role: str, content: str):
    """渲染聊天消息"""
    with st.chat_message(role):
        st.markdown(content)


def extract_customer_info_from_chat(messages: list) -> Dict[str, str]:
    """从对话中提取客户信息"""
    customer_info = {}

    # 简单的关键词提取（实际可以用LLM提取）
    for msg in messages:
        content = msg.get("content", "").lower()

        if "行业" in content or "industry" in content:
            # 提取行业信息
            for industry in ["金融", "制造", "零售", "政务", "电商", "教育", "医疗"]:
                if industry in content:
                    customer_info["industry"] = industry

        if "规模" in content or "大小" in content:
            for size in ["大型", "中型", "小型", "创业"]:
                if size in content:
                    customer_info["size"] = f"{size}企业"

        if "预算" in content or "budget" in content:
            if "百万" in content:
                customer_info["budget"] = "100-500万"
            elif "千万" in content:
                customer_info["budget"] = "500-2000万"
            elif "万" in content:
                customer_info["budget"] = "10-100万"

    return customer_info


def main():
    """主应用"""

    # 页面配置
    st.set_page_config(
        page_title=APP_NAME,
        page_icon="🤖",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # 初始化LLM
    llm = init_llm()

    # 侧边栏
    with st.sidebar:
        st.title(f"{APP_NAME}")
        st.caption(f"版本: {APP_VERSION}")

        st.divider()

        st.subheader("客户信息")

        col1, col2 = st.columns(2)
        with col1:
            industry = st.text_input("行业", value="金融")
            size = st.text_input("企业规模", value="大型企业")
        with col2:
            budget = st.text_input("预算范围", value="100-500万")

        pain_points = st.text_area(
            "核心痛点",
            value="业务流程复杂，效率低下",
            height=100
        )

        other_info = st.text_area("其他需求", value="", height=80)

        customer_info = {
            "industry": industry,
            "size": size,
            "budget": budget,
            "pain_points": pain_points,
            "other": other_info
        }

        # 更新session state
        st.session_state.customer_info = customer_info

        st.divider()

        # 快速操作按钮
        st.subheader("快速操作")
        if st.button("🔄 生成解决方案", use_container_width=True):
            with st.spinner("正在生成解决方案..."):
                try:
                    solution = llm.generate_solution(customer_info)
                    st.session_state.solution_content = solution
                    st.session_state.ppt_generated = False
                    st.success("✅ 解决方案生成成功！")
                except Exception as e:
                    st.error(f"生成失败: {str(e)}")

        if st.button("📊 生成架构图", use_container_width=True):
            if st.session_state.solution_content:
                with st.spinner("正在生成架构图描述..."):
                    try:
                        arch_desc = llm.generate_architecture_diagram_description(
                            st.session_state.solution_content
                        )
                        st.success("✅ 架构图描述生成成功！")
                        st.text_area("架构图描述", arch_desc, height=300)
                    except Exception as e:
                        st.error(f"生成失败: {str(e)}")
            else:
                st.warning("请先生成解决方案")

        if st.button("📄 导出PPT", use_container_width=True):
            if st.session_state.solution_content:
                with st.spinner("正在生成PPT..."):
                    try:
                        filename = f"解决方案_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pptx"
                        filepath = os.path.join(OUTPUT_DIR, filename)
                        generate_solution_ppt(customer_info, st.session_state.solution_content, filepath)
                        st.session_state.ppt_generated = True
                        st.success(f"✅ PPT生成成功！文件名：{filename}")
                    except Exception as e:
                        st.error(f"生成失败: {str(e)}")
            else:
                st.warning("请先生成解决方案")

        st.divider()

        # 知识库统计
        st.subheader("知识库")
        knowledge = load_knowledge_base()
        if knowledge:
            for key, value in knowledge.items():
                if value:
                    count = len(value.get("products", [])) if "products" in value else len(value.get("cases", [])) if "cases" in value else len(value.get("templates", []))
                    st.write(f"• {key}: {count} 条")
        else:
            st.caption("知识库为空")

        st.divider()

        # 下载链接
        if st.session_state.ppt_generated:
            st.subheader("下载")
            files = [f for f in os.listdir(OUTPUT_DIR) if f.endswith('.pptx')]
            if files:
                latest_file = files[-1]
                filepath = os.path.join(OUTPUT_DIR, latest_file)
                with open(filepath, "rb") as f:
                    st.download_button(
                        label="📥 下载最新PPT",
                        data=f.read(),
                        file_name=latest_file,
                        mime="application/vnd.openxmlformats-officedocument.presentationml.presentation"
                    )

    # 主内容区
    st.title("PDSA智能体 - 客户解决方案生成器")

    # 标签页
    tab1, tab2, tab3 = st.tabs(["💬 智能对话", "📋 解决方案", "📐 架构图"])

    # 标签页1：智能对话
    with tab1:
        st.header("与AI助手对话")

        # 显示历史消息
        for message in st.session_state.messages:
            render_chat_message(message["role"], message["content"])

        # 用户输入
        if prompt := st.chat_input("请描述您的需求或客户信息..."):
            # 显示用户消息
            st.session_state.messages.append({"role": "user", "content": prompt})
            render_chat_message("user", prompt)

            # AI回复
            with st.chat_message("assistant"):
                with st.spinner("AI正在思考..."):
                    try:
                        # 简单的回复逻辑
                        if "方案" in prompt or "solution" in prompt.lower():
                            if not st.session_state.solution_content:
                                solution = llm.generate_solution(customer_info)
                                st.session_state.solution_content = solution
                                st.markdown(solution)
                                st.session_state.messages.append({"role": "assistant", "content": solution})
                            else:
                                st.markdown("我已经为您生成了解决方案，请查看'解决方案'标签页")
                        else:
                            response = f"我理解您的需求：{prompt}\n\n我建议您在左侧填写完整的客户信息，然后点击'生成解决方案'按钮，我会为您生成完整的客户解决方案。"
                            st.markdown(response)
                            st.session_state.messages.append({"role": "assistant", "content": response})

                    except Exception as e:
                        st.error(f"处理失败: {str(e)}")

    # 标签页2：解决方案
    with tab2:
        st.header("客户解决方案")

        if st.session_state.solution_content:
            st.markdown(st.session_state.solution_content)
        else:
            st.info("请在左侧填写客户信息并点击'生成解决方案'按钮")

    # 标签页3：架构图
    with tab3:
        st.header("架构图生成")

        st.info("架构图生成功能基于文心一格API，需要配置API密钥后使用")

        if st.session_state.solution_content:
            st.subheader("当前解决方案的架构建议")

            # 显示架构图描述占位符
            with st.expander("查看架构图描述", expanded=False):
                st.markdown("""
                架构图描述将在这里显示...

                （配置文心一格API后，可以生成实际的架构图图片）
                """)

            # 架构图预览区域
            st.subheader("架构图预览")
            st.info("架构图图片将在这里显示")
        else:
            st.warning("请先生成解决方案")


if __name__ == "__main__":
    main()