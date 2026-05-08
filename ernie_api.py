"""
PDSA智能体 - 文心API集成
"""

import requests
import json
import time
from typing import Dict, List, Optional
from config import ERNIE_API_KEY, ERNIE_SECRET_KEY


class ErnieBot:
    """文心一言API封装"""

    def __init__(self):
        self.api_key = ERNIE_API_KEY
        self.secret_key = ERNIE_SECRET_KEY
        self.access_token = None
        self.token_expires_at = 0

    def get_access_token(self) -> str:
        """获取access_token"""
        if self.access_token and time.time() < self.token_expires_at:
            return self.access_token

        url = "https://aip.baidubce.com/oauth/2.0/token"
        params = {
            "grant_type": "client_credentials",
            "client_id": self.api_key,
            "client_secret": self.secret_key
        }

        try:
            response = requests.post(url, params=params, timeout=10)
            response.raise_for_status()
            result = response.json()

            self.access_token = result["access_token"]
            # 提前5分钟过期
            self.token_expires_at = time.time() + result["expires_in"] - 300
            return self.access_token
        except Exception as e:
            raise Exception(f"获取access_token失败: {str(e)}")

    def chat(
        self,
        messages: List[Dict[str, str]],
        model: str = "ernie-bot-4",
        temperature: float = 0.7,
        max_tokens: int = 4000
    ) -> str:
        """调用文心一言对话接口"""
        url = f"https://aip.baidubce.com/rpc/2.0/ai_custom/v1/wenxinworkshop/chat/{model}?access_token={self.get_access_token()}"

        payload = {
            "messages": messages,
            "temperature": temperature,
            "max_output_tokens": max_tokens
        }

        try:
            response = requests.post(url, json=payload, timeout=30)
            response.raise_for_status()
            result = response.json()

            if "result" in result:
                return result["result"]
            else:
                raise Exception(f"API返回错误: {result}")
        except Exception as e:
            raise Exception(f"调用文心一言失败: {str(e)}")

    def generate_solution(self, customer_info: Dict[str, str]) -> str:
        """生成客户解决方案"""
        system_prompt = """你是PDSA（产品侧售前解决方案）专家，擅长根据客户信息生成专业的解决方案。
你的输出需要包括：
1. 客户需求分析
2. 解决方案概述
3. 核心功能设计
4. 技术架构建议
5. 实施路径规划
6. 预期价值

输出格式要清晰、专业、有说服力。"""

        user_prompt = f"""请为以下客户生成解决方案：

客户信息：
- 行业：{customer_info.get('industry', '未知')}
- 企业规模：{customer_info.get('size', '未知')}
- 核心痛点：{customer_info.get('pain_points', '未知')}
- 预算范围：{customer_info.get('budget', '未知')}
- 其他需求：{customer_info.get('other', '无')}

请生成详细的客户解决方案。"""

        messages = [
            {"role": "user", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]

        return self.chat(messages)

    def generate_architecture_diagram_description(self, solution_content: str) -> str:
        """生成架构图描述（用于文心一格生成图片）"""
        prompt = f"""基于以下解决方案内容，生成一个清晰的架构图描述。
描述应该包括系统的主要组件、数据流向、技术栈等。
输出格式要详细且易于理解。

解决方案内容：
{solution_content[:2000]}

请生成架构图描述："""

        messages = [{"role": "user", "content": prompt}]
        return self.chat(messages, temperature=0.3)


# 模拟版本（当API不可用时使用）
class MockErnieBot:
    """模拟文心一言API（用于开发测试）"""

    def __init__(self):
        self.api_key = "mock_key"
        self.secret_key = "mock_secret"

    def get_access_token(self) -> str:
        return "mock_access_token"

    def chat(self, messages: List[Dict[str, str]], **kwargs) -> str:
        """模拟对话响应"""
        user_content = messages[-1].get("content", "")

        if "解决方案" in user_content:
            return self._mock_solution(user_content)
        elif "架构图" in user_content:
            return self._mock_architecture_description()
        else:
            return "我理解您的需求，正在为您生成方案..."

    def _mock_solution(self, prompt: str) -> str:
        """模拟生成解决方案"""
        return """
# 客户解决方案

## 1. 客户需求分析

基于您提供的信息，我们了解到客户是一家处于快速发展阶段的企业，面临着数字化转型和业务增长的双重挑战。主要需求包括：

- 提升业务运营效率
- 加强数据分析和决策支持
- 优化客户体验
- 降低运营成本

## 2. 解决方案概述

我们建议采用"智能业务平台"解决方案，通过云计算、人工智能和大数据技术，构建端到端的数字化业务体系。

### 核心价值：
- 提升运营效率 40%+
- 降低决策成本 30%+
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

本方案可根据您的具体需求进行定制化调整，期待与您深入沟通！
"""

    def _mock_architecture_description(self) -> str:
        """模拟生成架构图描述"""
        return """
智能业务平台架构图描述：

【用户层】
- Web前端界面
- 移动端APP
- 第三方系统接口

【应用服务层】
- 业务管理服务
- 数据分析服务
- 客户服务服务
- 用户权限服务
- 消息通知服务

【数据处理层】
- 数据采集引擎
- 数据清洗引擎
- 数据计算引擎
- 数据存储引擎

【基础设施层】
- 云计算资源
- 容器化平台
- 数据库集群
- 缓存集群
- 消息队列

【安全与运维层】
- 安全防护系统
- 监控告警系统
- 日志分析系统
- 自动化运维系统

数据流向：用户请求 → 应用服务层 → 数据处理层 → 基础设施层 → 返回结果
技术栈：Python/Go + React/Vue + MySQL/PostgreSQL + Redis + Kafka + Docker + K8s
"""