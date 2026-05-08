"""
PPT生成模块
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from typing import Dict, List


class PPTGenerator:
    """PPT生成器"""

    def __init__(self):
        self.ppt = Presentation()
        self._setup_styles()

    def _setup_styles(self):
        """设置PPT样式"""
        # 设置幻灯片大小为16:9
        self.ppt.slide_width = Inches(10)
        self.ppt.slide_height = Inches(5.625)

    def add_title_slide(self, title: str, subtitle: str = ""):
        """添加标题页"""
        slide_layout = self.ppt.slide_layouts[0]
        slide = self.ppt.slides.add_slide(slide_layout)

        title_shape = slide.shapes.title
        title_shape.text = title

        if subtitle:
            subtitle_shape = slide.placeholders[1]
            subtitle_shape.text = subtitle

        return slide

    def add_content_slide(self, title: str, content_items: List[str]):
        """添加内容页"""
        slide_layout = self.ppt.slide_layouts[1]
        slide = self.ppt.slides.add_slide(slide_layout)

        title_shape = slide.shapes.title
        title_shape.text = title

        body_shape = slide.shapes.placeholders[1]
        text_frame = body_shape.text_frame
        text_frame.clear()

        for item in content_items:
            p = text_frame.add_paragraph()
            p.text = item
            p.level = 0
            p.font.size = Pt(18)

        return slide

    def add_two_column_slide(self, title: str, left_content: List[str], right_content: List[str]):
        """添加两列内容页"""
        slide = self.ppt.slides.add_slide(self.ppt.slide_layouts[5])

        # 添加标题
        left = Inches(0.5)
        top = Inches(0.5)
        width = Inches(9)
        height = Inches(0.8)
        title_box = slide.shapes.add_textbox(left, top, width, height)
        title_frame = title_box.text_frame
        title_frame.text = title
        title_para = title_frame.paragraphs[0]
        title_para.font.size = Pt(32)
        title_para.font.bold = True

        # 左列
        left = Inches(0.5)
        top = Inches(1.5)
        width = Inches(4.25)
        height = Inches(3.5)
        left_box = slide.shapes.add_textbox(left, top, width, height)
        left_frame = left_box.text_frame
        left_frame.word_wrap = True

        for item in left_content:
            p = left_frame.add_paragraph()
            p.text = f"• {item}"
            p.font.size = Pt(16)

        # 右列
        left = Inches(5.25)
        right_box = slide.shapes.add_textbox(left, top, width, height)
        right_frame = right_box.text_frame
        right_frame.word_wrap = True

        for item in right_content:
            p = right_frame.add_paragraph()
            p.text = f"• {item}"
            p.font.size = Pt(16)

        return slide

    def add_text_slide(self, title: str, content: str):
        """添加文本内容页（支持长文本）"""
        slide_layout = self.ppt.slide_layouts[1]
        slide = self.ppt.slides.add_slide(slide_layout)

        title_shape = slide.shapes.title
        title_shape.text = title

        body_shape = slide.shapes.placeholders[1]
        text_frame = body_shape.text_frame
        text_frame.clear()
        text_frame.word_wrap = True

        # 按段落分割内容
        paragraphs = [p.strip() for p in content.split('\n') if p.strip()]

        for para_text in paragraphs:
            p = text_frame.add_paragraph()
            p.text = para_text
            p.font.size = Pt(16)
            p.space_after = Pt(12)

        return slide

    def save(self, filepath: str):
        """保存PPT"""
        self.ppt.save(filepath)
        return filepath


def generate_solution_ppt(customer_info: Dict, solution_content: str, output_path: str) -> str:
    """生成解决方案PPT"""

    generator = PPTGenerator()

    # 标题页
    customer_name = customer_info.get('company_name', '客户企业')
    generator.add_title_slide(
        f"{customer_name} 解决方案",
        "PDSA智能产品侧售前解决方案"
    )

    # 客户需求分析页
    generator.add_content_slide(
        "客户需求分析",
        [
            f"行业：{customer_info.get('industry', '未知')}",
            f"企业规模：{customer_info.get('size', '未知')}",
            f"核心痛点：{customer_info.get('pain_points', '未知')}",
            f"预算范围：{customer_info.get('budget', '未知')}",
        ]
    )

    # 解决方案概述页
    generator.add_text_slide(
        "解决方案概述",
        "基于客户需求和行业最佳实践，我们为您提供端到端的数字化解决方案，\n通过云计算、大数据和人工智能技术，助力企业实现数字化转型和业务增长。"
    )

    # 核心功能页（两列）
    generator.add_two_column_slide(
        "核心功能设计",
        [
            "业务流程自动化",
            "智能审批系统",
            "任务协同平台",
            "实时数据看板",
        ],
        [
            "智能预测分析",
            "自定义报表生成",
            "智能客服系统",
            "客户画像分析",
        ]
    )

    # 技术架构页
    generator.add_content_slide(
        "技术架构建议",
        [
            "混合云部署模式",
            "数据湖存储架构",
            "实时计算引擎",
            "多层安全防护",
            "高可用架构设计",
        ]
    )

    # 实施路径页
    generator.add_two_column_slide(
        "实施路径规划",
        [
            "阶段一：基础建设",
            "需求细化与方案设计",
            "系统部署与环境搭建",
            "数据迁移与清洗",
        ],
        [
            "阶段二：核心功能",
            "业务管理模块上线",
            "数据分析模块上线",
            "用户培训与推广",
        ]
    )

    # 预期价值页
    generator.add_content_slide(
        "预期价值",
        [
            "运营效率提升 40%+",
            "决策成本降低 30%+",
            "客户满意度提升 25%+",
            "年度成本节省约 ¥500万",
            "收入增长预期 15-20%",
        ]
    )

    # 保存PPT
    return generator.save(output_path)