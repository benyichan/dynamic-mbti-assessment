#!/usr/bin/env python3
"""
Dual Framework Personality Profile Report Generator (MBTI + Big Five)

Reads profile JSON, generates a self-contained HTML report with:
- MBTI: 4-axis diamond radar chart, type card, dimension breakdowns
- Big Five: 5-axis pentagon radar chart, profile interpretation, dimension breakdowns
- Cross-framework comparison section
- Shared observation timeline
- Assessment history

No external dependencies. All CSS and SVG are inline.
"""

import argparse
import html as html_module
import json
import math
import os
import sys
from datetime import datetime
from pathlib import Path

# --- Constants ---
# Skill directory: resolve relative to this script's location
SKILL_DIR = Path(__file__).parent.parent.resolve()
DEFAULT_PROFILE = str(SKILL_DIR / "mbti-profile.json")
DEFAULT_OUTPUT_DIR = Path.home() / "Desktop"

# --- 16 MBTI Type Descriptions ---
TYPE_DESCRIPTIONS = {
    "INTJ": {
        "name": "The Architect",
        "name_cn": "建筑师",
        "description": "战略性强、独立、坚定。INTJ将世界视为巨大的棋盘，不断分析系统并设计改进方案。他们重视能力和智力严谨性。",
        "traits": "战略愿景 · 系统规划 · 知识独立 · 高标准"
    },
    "INTP": {
        "name": "The Logician",
        "name_cn": "逻辑学家",
        "description": "分析性强、好奇、理论导向。INTP热爱探索抽象概念和发现逻辑不一致之处。他们是天生的批评者，追求理解而非应用。",
        "traits": "逻辑分析 · 创造性解题 · 知识好奇 · 多角度思考"
    },
    "ENTJ": {
        "name": "The Commander",
        "name_cn": "指挥官",
        "description": "大胆、战略性强、有魅力。ENTJ是天生的领导者，善于组织人力和资源追求雄心勃勃的目标。他们在挑战中蓬勃发展。",
        "traits": "领导力 · 战略规划 · 果断行动 · 组织能力"
    },
    "ENTP": {
        "name": "The Debater",
        "name_cn": "辩论家",
        "description": "创新、充满活力、善于辩论。ENTP热爱智力交锋和寻找新颖解决方案。他们到处看到可能性，享受挑战传统。",
        "traits": "创意思维 · 快速思考 · 适应力 · 说服力"
    },
    "INFJ": {
        "name": "The Advocate",
        "name_cn": "提倡者",
        "description": "理想主义、有同情心、有原则。INFJ是安静的远见者，将深刻的同理心与坚定的信念相结合。他们寻求理解人性并产生有意义的影响。",
        "traits": "深层洞察 · 原则信念 · 创意愿景 · 激励他人"
    },
    "INFP": {
        "name": "The Mediator",
        "name_cn": "调停者",
        "description": "理想主义、有同理心、有创造力。INFP由内在价值观引导，在一切事物中寻求真实性。他们拥有丰富的内心世界和帮助他人的愿望。",
        "traits": "同理心 · 创意表达 · 真诚 · 价值驱动决策"
    },
    "ENFJ": {
        "name": "The Protagonist",
        "name_cn": "主人公",
        "description": "有魅力、有激励力、有同理心。ENFJ是天生的导师，看到他人的潜力并努力激发。他们将愿景与同情结合，通过赋能来领导。",
        "traits": "人际洞察 · 激励领导 · 组织能力 · 同理沟通"
    },
    "ENFP": {
        "name": "The Campaigner",
        "name_cn": "竞选者",
        "description": "热情、有创造力、善于社交。ENFP是自由灵魂，视生活充满可能性。他们轻松与人建立联系，为一切带来感染力的热情。",
        "traits": "创造力 · 人际温暖 · 适应力 · 热情乐观"
    },
    "ISTJ": {
        "name": "The Inspector",
        "name_cn": "检查员",
        "description": "务实、严谨、可靠。ISTJ重视秩序、事实和经过验证的方法。他们是任何组织的支柱，确保系统顺利运行和标准得到维护。",
        "traits": "可靠性 · 注重细节 · 系统组织 · 忠诚"
    },
    "ISFJ": {
        "name": "The Defender",
        "name_cn": "保卫者",
        "description": "温暖、严谨、有保护欲。ISFJ将务实的可靠性与对他人的真诚关怀结合。他们是安静的守护者，确保人们得到支持和系统顺畅运行。",
        "traits": "奉献忠诚 · 注重细节 · 支持性 · 记忆偏好"
    },
    "ESTJ": {
        "name": "The Executive",
        "name_cn": "总经理",
        "description": "有组织、果断、直接。ESTJ是天生的管理者，重视秩序、传统和完成任务。他们以明确的期望领导，并对自己和他人保持高标准。",
        "traits": "组织领导 · 果断性 · 标准承诺 · 直接沟通"
    },
    "ESFJ": {
        "name": "The Consul",
        "name_cn": "执政官",
        "description": "有关怀、善于社交、有组织。ESFJ是社区建设者，通过专注关怀创造和谐。他们重视传统、联系和确保每个人都感到被包容。",
        "traits": "人际温暖 · 组织能力 · 社区建设 · 需求关注"
    },
    "ISTP": {
        "name": "The Virtuoso",
        "name_cn": "鉴赏家",
        "description": "务实、观察力强、独立。ISTP是动手解决问题的人，通过直接经验理解系统。他们重视效率并根据实际效果调整方法。",
        "traits": "技术解题 · 适应力 · 压力下的冷静 · 独立分析"
    },
    "ISFP": {
        "name": "The Adventurer",
        "name_cn": "探险家",
        "description": "有艺术性、观察力强、价值观驱动。ISFP是安静的创造者，通过行动而非言语表达自己。他们活在当下，追随内在价值观。",
        "traits": "美学敏感 · 真实表达 · 适应力 · 善良同理"
    },
    "ESTP": {
        "name": "The Entrepreneur",
        "name_cn": "企业家",
        "description": "大胆、务实、感知力强。ESTP是行动导向的问题解决者，活在当下。他们是快速思考者，在挑战中蓬勃发展，享受经过计算的风险。",
        "traits": "快速决策 · 适应力 · 说服沟通 · 危机管理"
    },
    "ESFP": {
        "name": "The Entertainer",
        "name_cn": "表演者",
        "description": "自发、充满活力、有趣。ESFP为一切带来欢乐和兴奋。他们活在当下，拥有让他人感到快乐和被包容的天赋。",
        "traits": "人际技巧 · 自发适应 · 实用解题 · 热情乐观"
    },
}

# --- Big Five Dimension Descriptions ---
BIG5_DIMENSION_INFO = {
    "O": {
        "label": "Openness",
        "label_cn": "开放性",
        "pole_high": "探索求新",
        "pole_low": "务实实干",
        "levels": {
            "low": {"name": "务实实干型", "desc": "喜欢具体、熟悉、已验证的事物。偏好明确指令和标准流程。", "traits": "执行力强 · 落地导向 · 稳健可靠"},
            "medium": {"name": "务实创新平衡型", "desc": "能在实践和创新之间灵活切换。既尊重传统方法，也愿意尝试新思路。", "traits": "适应力强 · 灵活切换 · 稳定桥梁"},
            "high": {"name": "探索求新型", "desc": "喜欢新概念、跨领域探索和抽象思考。对常规和重复感到厌倦。", "traits": "创造力强 · 跨域联想 · 概念化能力"},
        },
    },
    "C": {
        "label": "Conscientiousness",
        "label_cn": "尽责性",
        "pole_high": "严谨规划",
        "pole_low": "灵活自发",
        "levels": {
            "low": {"name": "灵活自发型", "desc": "适应性强，不依赖严格计划。凭直觉和灵感行动。", "traits": "应变力强 · 创意涌现 · 从容面对意外"},
            "medium": {"name": "弹性有序型", "desc": "能在有结构和无结构之间切换。重要任务有计划，日常事务较灵活。", "traits": "兼具规划与应变 · 不过度僵化"},
            "high": {"name": "严谨规划型", "desc": "高度组织化，有强烈的目标驱动力和时间管理意识。", "traits": "高执行力 · 可靠 · 注重细节规范"},
        },
    },
    "E": {
        "label": "Extraversion",
        "label_cn": "外倾性",
        "pole_high": "社交活力",
        "pole_low": "深度内省",
        "levels": {
            "low": {"name": "深度内省型", "desc": "独立思考者，在安静环境中表现最佳。沟通风格精炼。", "traits": "深层分析 · 独立判断 · 专注力强"},
            "medium": {"name": "适社交型", "desc": "能在独处和社交间自如切换。需要时能主动社交。", "traits": "社交弹性 · 适应不同场景"},
            "high": {"name": "社交活力型", "desc": "从人际互动中获取能量。善于激发团队氛围。", "traits": "沟通影响力 · 团队激活 · 快速建关系"},
        },
    },
    "A": {
        "label": "Agreeableness",
        "label_cn": "宜人性",
        "pole_high": "温暖协作",
        "pole_low": "独立批判",
        "levels": {
            "low": {"name": "独立批判型", "desc": "重视逻辑和客观性高于人际和谐。不回避冲突。", "traits": "分析力强 · 独立判断 · 不回避难题"},
            "medium": {"name": "原则合作型", "desc": "在合作与独立判断之间平衡。能体谅他人，也为原则发声。", "traits": "同理心+批判思维 · 调解角色"},
            "high": {"name": "温暖协作型", "desc": "天生关心他人感受和团队和谐。善于营造包容氛围。", "traits": "同理心 · 团队凝聚 · 冲突化解"},
        },
    },
    "N": {
        "label": "Neuroticism",
        "label_cn": "神经质/情绪稳定性",
        "pole_high": "情绪敏感",
        "pole_low": "情绪稳健",
        "levels": {
            "low": {"name": "情绪稳健型", "desc": "情绪波动小，面对压力保持冷静和理性。自信度高。", "traits": "压力应对力强 · 决策稳定 · 自信"},
            "medium": {"name": "适度敏感型", "desc": "正常的情绪波动范围，能感知压力但不过度反应。", "traits": "情绪感知力适中 · 有风险警觉"},
            "high": {"name": "情绪敏感型", "desc": "对外界刺激和内部压力反应强烈。情绪起伏较大。", "traits": "细腻感知力 · 风险警觉 · 共情深度"},
        },
    },
}

# --- MBTI Dimension Config ---
MBTI_DIMENSION_CONFIG = {
    "EI": {
        "pole_first": "E", "pole_second": "I",
        "label_first": "Extraversion", "label_second": "Introversion",
        "label_cn_first": "外向", "label_cn_second": "内向",
        "axis_angle": 90,
    },
    "SN": {
        "pole_first": "S", "pole_second": "N",
        "label_first": "Sensing", "label_second": "Intuition",
        "label_cn_first": "实感", "label_cn_second": "直觉",
        "axis_angle": 0,
    },
    "TF": {
        "pole_first": "T", "pole_second": "F",
        "label_first": "Thinking", "label_second": "Feeling",
        "label_cn_first": "思维", "label_cn_second": "情感",
        "axis_angle": 180,
    },
    "JP": {
        "pole_first": "J", "pole_second": "P",
        "label_first": "Judging", "label_second": "Perceiving",
        "label_cn_first": "判断", "label_cn_second": "感知",
        "axis_angle": 270,
    },
}

# --- Big Five Dimension Config ---
BIG5_DIMENSION_CONFIG = {
    "O": {"axis_angle": 90},   # right
    "C": {"axis_angle": 162},  # lower-right (72° clockwise from top)
    "E": {"axis_angle": 234},  # lower-left
    "A": {"axis_angle": 306},  # upper-left
    "N": {"axis_angle": 18},   # upper-right (18° clockwise from top)
}


def load_profile(path):
    """Load profile JSON, return None if file missing or invalid."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return None


def radar_point(angle_deg, radius_fraction, cx=200, cy=200, r=150):
    """Convert angle and radius fraction to SVG coordinates."""
    angle_rad = math.radians(angle_deg - 90)
    x = cx + r * radius_fraction * math.cos(angle_rad)
    y = cy + r * radius_fraction * math.sin(angle_rad)
    return x, y


def generate_mbti_radar_svg(mbti_dims):
    """Generate inline SVG diamond radar chart for 4 MBTI dimensions."""
    cx, cy, r = 200, 200, 150
    svg_width, svg_height = 450, 450

    dim_order = ["SN", "EI", "TF", "JP"]

    # Background grid (4 concentric diamond shapes)
    grid_levels = [0.25, 0.50, 0.75, 1.00]
    grid_paths = []
    for level in grid_levels:
        points = []
        for dim_key in dim_order:
            angle = MBTI_DIMENSION_CONFIG[dim_key]["axis_angle"]
            px, py = radar_point(angle, level, cx, cy, r)
            points.append(f"{px:.1f},{py:.1f}")
        grid_paths.append(f'<polygon points="{" ".join(points)}" fill="none" stroke="#e5e5ea" stroke-width="1"/>')

    # Axis lines
    axis_lines = []
    for dim_key in dim_order:
        angle = MBTI_DIMENSION_CONFIG[dim_key]["axis_angle"]
        px, py = radar_point(angle, 1.0, cx, cy, r)
        axis_lines.append(f'<line x1="{cx}" y1="{cy}" x2="{px:.1f}" y2="{py:.1f}" stroke="#d1d1d6" stroke-width="1"/>')

    # Data polygon
    has_data = False
    data_points = []
    for dim_key in dim_order:
        dim = mbti_dims.get(dim_key, {})
        total = sum(obs.get("weight", 0) for obs in dim.get("observations", []))
        if total > 0:
            has_data = True
            score = dim.get("score", 50)
            fraction = score / 100
        else:
            fraction = 0.5
        angle = MBTI_DIMENSION_CONFIG[dim_key]["axis_angle"]
        px, py = radar_point(angle, max(fraction, 0.05), cx, cy, r)
        data_points.append(f"{px:.1f},{py:.1f}")

    data_polygon = ""
    data_dots = ""
    if has_data:
        data_polygon = f'<polygon points="{" ".join(data_points)}" fill="rgba(59,130,246,0.3)" stroke="rgba(59,130,246,0.8)" stroke-width="2"/>'
        for i, dim_key in enumerate(dim_order):
            dim = mbti_dims.get(dim_key, {})
            total = sum(obs.get("weight", 0) for obs in dim.get("observations", []))
            if total > 0:
                coords = data_points[i].split(",")
                data_dots += f'<circle cx="{coords[0]}" cy="{coords[1]}" r="4" fill="#3b82f6"/>'

    # Axis labels
    axis_labels = ""
    for dim_key in dim_order:
        cfg = MBTI_DIMENSION_CONFIG[dim_key]
        angle = cfg["axis_angle"]
        dim = mbti_dims.get(dim_key, {})
        score = dim.get("score", 50)
        total = sum(obs.get("weight", 0) for obs in dim.get("observations", []))

        first_x, first_y = radar_point(angle, 1.0 + 0.08, cx, cy, r)
        second_x, second_y = radar_point(angle + 180, 1.0 + 0.08, cx, cy, r)

        if angle == 0:
            first_x -= 15; second_x -= 15; first_y -= 5; second_y += 15
        elif angle == 90:
            first_x += 5; second_x -= 40
        elif angle == 180:
            first_x -= 15; second_x -= 15; first_y += 15; second_y -= 5
        elif angle == 270:
            first_x -= 45; second_x += 5

        # ponytail: two dims share each corner; offset apart
        if dim_key == "SN":
            first_x -= 20  # S left
            second_x -= 20  # N left
        elif dim_key == "TF":
            first_x += 20  # T right
            second_x += 20  # F right
        elif dim_key == "EI":
            first_y -= 15  # E up
            second_y += 15  # I down
        elif dim_key == "JP":
            first_y -= 15  # J up
            second_y += 15  # P down

        # score label offset: dims at same corner need separation
        score_x_offset = {"SN": -20, "EI": 0, "TF": 20, "JP": 0}.get(dim_key, 0)
        score_y_offset = {"SN": 0, "EI": 0, "TF": 0, "JP": 0}.get(dim_key, 0)

        axis_labels += f'<text x="{first_x:.0f}" y="{first_y:.0f}" font-size="13" font-weight="bold" fill="#86868b" text-anchor="middle">{cfg["pole_first"]}  {cfg["label_cn_first"]}</text>'
        axis_labels += f'<text x="{second_x:.0f}" y="{second_y:.0f}" font-size="13" font-weight="bold" fill="#86868b" text-anchor="middle">{cfg["pole_second"]}  {cfg["label_cn_second"]}</text>'

        if total > 0:
            score_x, score_y = radar_point(angle, 0.35, cx, cy, r)
            score_x += score_x_offset
            score_y += score_y_offset
            axis_labels += f'<text x="{score_x:.0f}" y="{score_y:.0f}" font-size="11" fill="#3b82f6" text-anchor="middle">{score}</text>'

    svg = f'''<svg width="{svg_width}" height="{svg_height}" viewBox="0 0 {svg_width} {svg_height}" xmlns="http://www.w3.org/2000/svg">
    <rect width="{svg_width}" height="{svg_height}" fill="rgba(255,255,255,0.85)" rx="12"/>
    {"\\n".join(grid_paths)}
    {"\\n".join(axis_lines)}
    {data_polygon}
    {data_dots}
    {axis_labels}
</svg>'''
    return svg


def generate_big5_radar_svg(big5_dims):
    """Generate inline SVG pentagon radar chart for 5 Big Five dimensions."""
    cx, cy, r = 200, 200, 150
    svg_width, svg_height = 450, 450

    dim_order = ["O", "C", "E", "A", "N"]

    # Background grid (4 concentric pentagons)
    grid_levels = [0.25, 0.50, 0.75, 1.00]
    grid_paths = []
    for level in grid_levels:
        points = []
        for dim_key in dim_order:
            angle = BIG5_DIMENSION_CONFIG[dim_key]["axis_angle"]
            px, py = radar_point(angle, level, cx, cy, r)
            points.append(f"{px:.1f},{py:.1f}")
        grid_paths.append(f'<polygon points="{" ".join(points)}" fill="none" stroke="#e5e5ea" stroke-width="1"/>')

    # Axis lines
    axis_lines = []
    for dim_key in dim_order:
        angle = BIG5_DIMENSION_CONFIG[dim_key]["axis_angle"]
        px, py = radar_point(angle, 1.0, cx, cy, r)
        axis_lines.append(f'<line x1="{cx}" y1="{cy}" x2="{px:.1f}" y2="{py:.1f}" stroke="#d1d1d6" stroke-width="1"/>')

    # Data polygon
    has_data = False
    data_points = []
    for dim_key in dim_order:
        dim = big5_dims.get(dim_key, {})
        total = sum(obs.get("weight", 0) for obs in dim.get("observations", []))
        if total > 0:
            has_data = True
            score = dim.get("score", 50)
            fraction = score / 100
        else:
            fraction = 0.5
        angle = BIG5_DIMENSION_CONFIG[dim_key]["axis_angle"]
        px, py = radar_point(angle, max(fraction, 0.05), cx, cy, r)
        data_points.append(f"{px:.1f},{py:.1f}")

    data_polygon = ""
    data_dots = ""
    if has_data:
        data_polygon = f'<polygon points="{" ".join(data_points)}" fill="rgba(139,92,246,0.3)" stroke="rgba(139,92,246,0.8)" stroke-width="2"/>'
        for i, dim_key in enumerate(dim_order):
            dim = big5_dims.get(dim_key, {})
            total = sum(obs.get("weight", 0) for obs in dim.get("observations", []))
            if total > 0:
                coords = data_points[i].split(",")
                data_dots += f'<circle cx="{coords[0]}" cy="{coords[1]}" r="4" fill="#8B5CF6"/>'

    # Axis labels
    axis_labels = ""
    for dim_key in dim_order:
        info = BIG5_DIMENSION_INFO[dim_key]
        angle = BIG5_DIMENSION_CONFIG[dim_key]["axis_angle"]
        dim = big5_dims.get(dim_key, {})
        score = dim.get("score", 50)
        total = sum(obs.get("weight", 0) for obs in dim.get("observations", []))

        # High pole label (outer)
        high_x, high_y = radar_point(angle, 1.0 + 0.10, cx, cy, r)
        # Low pole label (opposite direction, near center)
        low_x, low_y = radar_point(angle + 180, 0.35, cx, cy, r)

        axis_labels += f'<text x="{high_x:.0f}" y="{high_y:.0f}" font-size="12" font-weight="bold" fill="#86868b" text-anchor="middle">{dim_key}  {info["label_cn"]}</text>'
        axis_labels += f'<text x="{low_x:.0f}" y="{low_y:.0f}" font-size="10" fill="#aeaeb2" text-anchor="middle">{info["pole_low"]}</text>'

        if total > 0:
            score_x, score_y = radar_point(angle, 0.55, cx, cy, r)
            axis_labels += f'<text x="{score_x:.0f}" y="{score_y:.0f}" font-size="11" fill="#8B5CF6" text-anchor="middle">{score}</text>'

    svg = f'''<svg width="{svg_width}" height="{svg_height}" viewBox="0 0 {svg_width} {svg_height}" xmlns="http://www.w3.org/2000/svg">
    <rect width="{svg_width}" height="{svg_height}" fill="rgba(255,255,255,0.85)" rx="12"/>
    {"\\n".join(grid_paths)}
    {"\\n".join(axis_lines)}
    {data_polygon}
    {data_dots}
    {axis_labels}
</svg>'''
    return svg


def get_level(score):
    """Determine low/medium/high level from a 0-100 score."""
    if score < 35:
        return "low"
    elif score > 65:
        return "high"
    else:
        return "medium"


def generate_mbti_dim_card(dim_key, dim_data):
    """Generate an HTML score bar for an MBTI dimension."""
    cfg = MBTI_DIMENSION_CONFIG[dim_key]
    score = dim_data.get("score", 50)
    total = sum(obs.get("weight", 0) for obs in dim_data.get("observations", []))
    confidence = dim_data.get("confidence", 0)

    if total == 0:
        preference = "待观察"
        pref_color = "#999"
        bar_fill = 50
    elif score > 50:
        preference = f"{cfg['pole_first']} ({cfg['label_cn_first']})"
        pref_color = "#3b82f6"
        bar_fill = score
    elif score < 50:
        preference = f"{cfg['pole_second']} ({cfg['label_cn_second']})"
        pref_color = "#3b82f6"
        bar_fill = score
    else:
        preference = "平衡"
        pref_color = "#888"
        bar_fill = 50

    first_count = sum(obs.get("weight", 0) for obs in dim_data.get("observations", []) if obs.get("pole") == cfg["pole_first"])
    second_count = sum(obs.get("weight", 0) for obs in dim_data.get("observations", []) if obs.get("pole") == cfg["pole_second"])

    bar_html = f'''
    <div class="dim-card mbti-card">
        <div class="dim-header">
            <span class="dim-label">{cfg["pole_first"]}/{cfg["pole_second"]} — {cfg["label_cn_first"]}/{cfg["label_cn_second"]}</span>
            <span class="dim-pref mbti-pref">{preference}</span>
        </div>
        <div class="score-bar-container">
            <span class="bar-label-left">{cfg["pole_first"]}</span>
            <div class="score-bar">
                <div class="score-bar-fill mbti-fill" style="width:{bar_fill}%"></div>
            </div>
            <span class="bar-label-right">{cfg["pole_second"]}</span>
        </div>
        <div class="dim-stats">
            <span>分数: {score}/100</span>
            <span>置信度: {confidence:.0%}</span>
            <span>{cfg["pole_first"]}权重: {first_count} | {cfg["pole_second"]}权重: {second_count}</span>
        </div>
        <div class="confidence-bar-container">
            <div class="confidence-bar" style="width:{confidence*100}%"></div>
        </div>
    </div>'''
    return bar_html


def generate_big5_dim_card(dim_key, dim_data):
    """Generate an HTML score bar for a Big Five dimension."""
    info = BIG5_DIMENSION_INFO[dim_key]
    score = dim_data.get("score", 50)
    total = sum(obs.get("weight", 0) for obs in dim_data.get("observations", []))
    confidence = dim_data.get("confidence", 0)
    level = get_level(score)
    level_info = info["levels"][level]

    if total == 0:
        preference = "待观察"
        pref_color = "#999"
    elif score > 65:
        preference = f"{info['pole_high']} ({level_info['name']})"
        pref_color = "#8B5CF6"
    elif score < 35:
        preference = f"{info['pole_low']} ({level_info['name']})"
        pref_color = "#F59E0B"
    else:
        preference = f"中等 ({level_info['name']})"
        pref_color = "#6B7280"

    bar_html = f'''
    <div class="dim-card big5-card">
        <div class="dim-header">
            <span class="dim-label">{dim_key} — {info["label_cn"]}</span>
            <span class="dim-pref big5-pref">{preference}</span>
        </div>
        <div class="score-bar-container">
            <span class="bar-label-left">{info["pole_high"]}</span>
            <div class="score-bar big5-bar">
                <div class="score-bar-fill big5-fill" style="width:{score}%"></div>
            </div>
            <span class="bar-label-right">{info["pole_low"]}</span>
        </div>
        <div class="dim-stats">
            <span>分数: {score}/100</span>
            <span>置信度: {confidence:.0%}</span>
            <span>等级: {level_info["name"]}</span>
        </div>
        <div class="level-desc">{level_info["desc"]}</div>
        <div class="level-traits">{level_info["traits"]}</div>
        <div class="confidence-bar-container">
            <div class="confidence-bar big5-confidence" style="width:{confidence*100}%"></div>
        </div>
    </div>'''
    return bar_html


def generate_evidence_list(dim_key, dim_data, limit=6):
    """Generate HTML for evidence observations for a dimension."""
    observations = dim_data.get("observations", [])
    if not observations:
        return '<div class="evidence-empty">尚无观察数据</div>'

    sorted_obs = sorted(observations, key=lambda o: o.get("date", ""), reverse=True)[:limit]

    html = '<div class="evidence-list">'
    for obs in sorted_obs:
        pole = obs.get("pole", "?")
        weight = obs.get("weight", 1)
        weight_label = {1: "弱", 2: "中", 3: "强"}.get(weight, "?")
        date = obs.get("date", "")
        signal = obs.get("signal", "")
        context = obs.get("context", "")

        html += f'''
        <div class="evidence-item">
            <span class="evidence-pole pole-{pole}">{pole}</span>
            <span class="evidence-weight weight-{weight}">{weight_label}</span>
            <span class="evidence-signal">{html_module.escape(signal)}</span>
            <span class="evidence-context">{html_module.escape(context)}</span>
            <span class="evidence-date">{html_module.escape(date)}</span>
        </div>'''
    html += '</div>'
    return html


def generate_observation_timeline(all_observations, limit=20):
    """Generate HTML timeline of all observations sorted by date."""
    if not all_observations:
        return '<div class="timeline-empty">尚无行为观察记录</div>'

    sorted_obs = sorted(all_observations, key=lambda o: o.get("date", ""), reverse=True)[:limit]

    html = '<div class="observation-timeline">'
    for obs in sorted_obs:
        dim_key = obs.get("dimension", "")
        pole = obs.get("pole", "?")
        weight = obs.get("weight", 1)
        weight_label = {1: "弱", 2: "中", 3: "强"}.get(weight, "?")
        date = obs.get("date", "")
        signal = obs.get("signal", "")
        context = obs.get("context", "")

        html += f'''
        <div class="timeline-item">
            <div class="timeline-date">{html_module.escape(date)}</div>
            <div class="timeline-content">
                <span class="timeline-dim">{html_module.escape(dim_key)}</span>
                <span class="timeline-pole pole-{pole}">{pole}</span>
                <span class="timeline-weight weight-{weight}">{weight_label}</span>
                <span class="timeline-signal">{html_module.escape(signal)}</span>
                {f'<span class="timeline-context">{html_module.escape(context)}</span>' if context else ''}
            </div>
        </div>'''
    html += '</div>'
    return html


def generate_comparison_section(mbti_dims, big5_dims):
    """Generate cross-framework comparison section."""
    mapping_rows = [
        ("EI", "E", "外倾性 Extraversion", "强"),
        ("SN", "O", "开放性 Openness", "强"),
        ("JP", "C", "尽责性 Conscientiousness", "中等"),
        ("TF", "A", "宜人性 Agreeableness", "弱（部分）"),
        ("—", "N", "神经质 Neuroticism", "无MBTI对应"),
    ]

    rows_html = ""
    for mbti_dim, big5_dim, label, strength in mapping_rows:
        mbti_score = mbti_dims.get(mbti_dim, {}).get("score", "—") if mbti_dim != "—" else "—"
        big5_score = big5_dims.get(big5_dim, {}).get("score", "—")

        if isinstance(mbti_score, (int, float)) and mbti_score != "—":
            mbti_score_str = str(mbti_score)
        else:
            mbti_score_str = "—"

        if isinstance(big5_score, (int, float)):
            big5_score_str = str(big5_score)
        else:
            big5_score_str = "—"

        strength_class = {"强": "comp-strong", "中等": "comp-medium", "弱（部分）": "comp-weak", "无MBTI对应": "comp-none"}[strength]

        rows_html += f'''
        <tr>
            <td class="comp-mbti">{mbti_dim if mbti_dim != "—" else "<em>无</em>"}</td>
            <td class="comp-score">{mbti_score_str}</td>
            <td class="comp-big5">{big5_dim}</td>
            <td class="comp-score">{big5_score_str}</td>
            <td class="comp-label">{label}</td>
            <td class="comp-strength {strength_class}">{strength}</td>
        </tr>'''

    html = f'''
    <div class="comparison-section">
        <div class="section-title">双框架对照</div>
        <div class="comparison-note">MBTI与Big Five维度的映射关系。绿色=强映射，蓝色=中等映射，黄色=弱映射，紫色=无MBTI对应。</div>
        <table class="comparison-table">
            <thead>
                <tr><th>MBTI维度</th><th>MBTI分数</th><th>Big5维度</th><th>Big5分数</th><th>对应维度</th><th>映射强度</th></tr>
            </thead>
            <tbody>
                {rows_html}
            </tbody>
        </table>
    </div>'''
    return html


def generate_history_timeline(history):
    """Generate HTML timeline of assessment history."""
    if not history:
        return '<div class="timeline-empty">尚无评估历史记录</div>'

    html = '<div class="history-timeline">'
    for entry in history:
        date = entry.get("date", "")
        mbti_type = entry.get("mbti_type", "???")
        note = entry.get("note", "")

        type_desc = TYPE_DESCRIPTIONS.get(mbti_type, {})
        type_name = type_desc.get("name_cn", "") if mbti_type in TYPE_DESCRIPTIONS else ""

        html += f'''
        <div class="history-item">
            <div class="history-date">{html_module.escape(date)}</div>
            <div class="history-type">{html_module.escape(mbti_type)} {html_module.escape(type_name)}</div>
            <div class="history-note">{html_module.escape(note)}</div>
        </div>'''
    html += '</div>'
    return html


def generate_no_data_html():
    """Generate HTML page when no profile data exists."""
    return '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>人格画像 — 无数据</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; background: #f5f7fa; color: #333; display: flex; justify-content: center; align-items: center; min-height: 100vh; }
        .no-data-card { background: white; border-radius: 12px; padding: 40px; max-width: 520px; text-align: center; box-shadow: 0 2px 12px rgba(0,0,0,0.08); }
        .no-data-icon { font-size: 64px; margin-bottom: 20px; }
        .no-data-title { font-size: 24px; font-weight: 600; margin-bottom: 12px; }
        .no-data-desc { font-size: 16px; color: #666; line-height: 1.6; }
        .no-data-tip { background: #d6e4ff; border-radius: 8px; padding: 16px; margin-top: 20px; font-size: 14px; color: #3b82f6; }
    </style>
</head>
<body>
    <div class="no-data-card">
        <div class="no-data-icon">&#128172;</div>
        <div class="no-data-title">尚无人格观察数据</div>
        <div class="no-data-desc">在日常对话中自然交流，系统会逐步记录你的行为信号并构建双框架人格画像（MBTI + Big Five）。</div>
        <div class="no-data-tip">提示：提及"MBTI测评"、"Big Five"、"人格分析"或使用 /dynamic-mbti-assessment 可触发全量回顾和画像更新。</div>
    </div>
</body>
</html>'''


def collect_all_observations(profile):
    """Collect all observations from both MBTI and Big Five dimensions."""
    all_obs = []
    mbti_dims = profile.get("mbti", {}).get("dimensions", {})
    big5_dims = profile.get("big5", {}).get("dimensions", {})

    # Collect from MBTI dimensions (dedup by ID since some observations appear in both)
    seen_ids = set()
    for dim_key, dim_data in mbti_dims.items():
        for obs in dim_data.get("observations", []):
            obs_id = obs.get("id", "")
            if obs_id not in seen_ids:
                obs["dim_key"] = dim_key
                obs["framework"] = "MBTI"
                all_obs.append(obs)
                seen_ids.add(obs_id)

    for dim_key, dim_data in big5_dims.items():
        for obs in dim_data.get("observations", []):
            obs_id = obs.get("id", "")
            if obs_id not in seen_ids:
                obs["dim_key"] = dim_key
                obs["framework"] = "Big5"
                all_obs.append(obs)
                seen_ids.add(obs_id)

    return all_obs


def migrate_v1_to_v2(profile):
    """Migrate v1.0 single-framework profile to v2.0 dual-framework format."""
    if profile.get("metadata", {}).get("version") == "2.0":
        return profile  # already v2
    if "mbti" in profile and "big5" in profile:
        return profile  # already has dual structure

    # V1 format: top-level 'dimensions', 'current_type', 'type_confidence'
    old_dims = profile.get("dimensions", {})
    old_type = profile.get("current_type", None)
    old_conf = profile.get("type_confidence", 0.0)
    old_history = profile.get("assessment_history", [])

    # Re-map MBTI observations into Big5 dimensions
    mapping = {"EI": "E", "SN": "O", "JP": "C"}  # strong mappings
    partial_mapping = {"TF": "A"}  # partial mapping (reduce weight)

    big5_dims = {}
    for dim_key in ["O", "C", "E", "A", "N"]:
        big5_dims[dim_key] = {
            "label": {"O": "Openness", "C": "Conscientiousness", "E": "Extraversion", "A": "Agreeableness", "N": "Neuroticism"}[dim_key],
            "label_cn": {"O": "开放性", "C": "尽责性", "E": "外倾性", "A": "宜人性", "N": "神经质"}[dim_key],
            "pole_first": "high", "pole_second": "low",
            "score": 50, "confidence": 0.0, "observations": []
        }

    # Cross-map MBTI observations to Big5
    for mbti_dim, big5_dim in mapping.items():
        for obs in old_dims.get(mbti_dim, {}).get("observations", []):
            pole_map = {
                "EI": {"E": "high", "I": "low"},
                "SN": {"S": "low", "N": "high"},
                "JP": {"J": "high", "P": "low"}
            }[mbti_dim]
            big5_obs = {
                "id": obs.get("id", ""),
                "date": obs.get("date", ""),
                "signal": obs.get("signal", ""),
                "dimension": big5_dim,
                "pole": pole_map.get(obs.get("pole", ""), "high"),
                "weight": obs.get("weight", 1),
                "context": obs.get("context", ""),
                "mapped_from_mbti": mbti_dim
            }
            big5_dims[big5_dim]["observations"].append(big5_obs)

    # Partial mapping: TF -> A (reduce weight by 1, min 1)
    for obs in old_dims.get("TF", {}).get("observations", []):
        if obs.get("pole") in ("F",):
            big5_obs = {
                "id": obs.get("id", ""),
                "date": obs.get("date", ""),
                "signal": obs.get("signal", ""),
                "dimension": "A",
                "pole": "high",
                "weight": max(1, obs.get("weight", 1) - 1),
                "context": obs.get("context", ""),
                "mapped_from_mbti": "TF"
            }
            big5_dims["A"]["observations"].append(big5_obs)
        elif obs.get("pole") in ("T",):
            # Only map if signal involves cooperation/trust aspects
            signal = obs.get("signal", "")
            cooperation_keywords = ["合作", "信任", "和谐", "共识", "团队", "他人感受"]
            if any(kw in signal for kw in cooperation_keywords):
                big5_obs = {
                    "id": obs.get("id", ""),
                    "date": obs.get("date", ""),
                    "signal": signal,
                    "dimension": "A",
                    "pole": "low",
                    "weight": max(1, obs.get("weight", 1) - 1),
                    "context": obs.get("context", ""),
                    "mapped_from_mbti": "TF"
                }
                big5_dims["A"]["observations"].append(big5_obs)

    # Recalculate Big5 scores
    for dim_key, dim_data in big5_dims.items():
        sum_high = sum(obs.get("weight", 0) for obs in dim_data["observations"] if obs.get("pole") == "high")
        sum_low = sum(obs.get("weight", 0) for obs in dim_data["observations"] if obs.get("pole") == "low")
        total = sum_high + sum_low
        if total > 0:
            dim_data["score"] = round(sum_high / total * 100)
            data_conf = min(total / 15, 1.0)
            clarity = abs(dim_data["score"] - 50) / 50
            dim_data["confidence"] = data_conf * (0.5 + 0.5 * clarity)

    # Build v2 profile
    mbti_obs_count = sum(len(d.get("observations", [])) for d in old_dims.values())
    big5_obs_count = sum(len(d.get("observations", [])) for d in big5_dims.values())
    total_obs = mbti_obs_count + big5_obs_count

    new_profile = {
        "metadata": {
            "version": "2.0",
            "created": profile.get("metadata", {}).get("created", datetime.now().isoformat()),
            "last_updated": datetime.now().isoformat(),
            "total_observations": total_obs
        },
        "mbti": {
            "dimensions": old_dims,
            "current_type": old_type,
            "type_confidence": old_conf
        },
        "big5": {
            "dimensions": big5_dims,
            "profile_confidence": sum(d.get("confidence", 0) for d in big5_dims.values()) / 5
        },
        "assessment_history": old_history
    }
    return new_profile


def generate_html(profile):
    """Assemble complete HTML report from profile data."""
    metadata = profile.get("metadata", {})
    mbti_section = profile.get("mbti", {})
    big5_section = profile.get("big5", {})
    mbti_dims = mbti_section.get("dimensions", {})
    big5_dims = big5_section.get("dimensions", {})
    current_type = mbti_section.get("current_type", "????")
    type_confidence = mbti_section.get("type_confidence", 0)
    big5_confidence = big5_section.get("profile_confidence", 0)
    history = profile.get("assessment_history", [])
    total_obs = metadata.get("total_observations", 0)

    # MBTI type info
    type_is_valid = "?" not in current_type and current_type is not None
    type_info = TYPE_DESCRIPTIONS.get(current_type, {}) if type_is_valid else {}
    type_name_en = type_info.get("name", "Analyzing...") if type_is_valid else "分析中..."
    type_name_cn = type_info.get("name_cn", "") if type_is_valid else ""
    type_description = type_info.get("description", "") if type_is_valid else "数据积累不足，尚未能确定类型。"
    type_traits = type_info.get("traits", "") if type_is_valid else ""

    # Big Five profile description
    big5_profile_desc = ""
    big5_level_names = []
    for dim_key in ["O", "C", "E", "A", "N"]:
        dim_data = big5_dims.get(dim_key, {})
        score = dim_data.get("score", 50)
        level = get_level(score)
        level_info = BIG5_DIMENSION_INFO[dim_key]["levels"][level]
        big5_level_names.append(f"{dim_key}({level_info['name']})")
    big5_profile_desc = " · ".join(big5_level_names)

    # Data warning
    data_warning = ""
    if total_obs < 5:
        data_warning = '<div class="data-warning">⚠️ 数据量较少（{}条观察），结果仅供参考。随着更多交互，画像会逐步完善。</div>'.format(total_obs)

    # Radar charts
    mbti_radar = generate_mbti_radar_svg(mbti_dims)
    big5_radar = generate_big5_radar_svg(big5_dims)

    # Dimension cards
    mbti_cards = ""
    for dim_key in ["EI", "SN", "TF", "JP"]:
        dim_data = mbti_dims.get(dim_key, {})
        mbti_cards += generate_mbti_dim_card(dim_key, dim_data)
        mbti_cards += generate_evidence_list(dim_key, dim_data, 5)

    big5_cards = ""
    for dim_key in ["O", "C", "E", "A", "N"]:
        dim_data = big5_dims.get(dim_key, {})
        big5_cards += generate_big5_dim_card(dim_key, dim_data)
        big5_cards += generate_evidence_list(dim_key, dim_data, 5)

    # Comparison
    comparison = generate_comparison_section(mbti_dims, big5_dims)

    # Timeline
    all_observations = collect_all_observations(profile)
    obs_timeline = generate_observation_timeline(all_observations)

    # History
    history_timeline = generate_history_timeline(history)

    # Dates
    created = metadata.get("created", "")
    last_updated = metadata.get("last_updated", "")
    generated_date = datetime.now().strftime("%Y-%m-%d %H:%M")

    # Function-level analysis (new deep sections)
    functions = profile.get("functions", {})
    has_fn_data = any(len(f.get("observations", [])) > 0 for f in functions.values()) if functions else False

    function_stack_html = generate_function_stack_html(functions)
    grip_stress_html = generate_grip_stress_html(functions, big5_dims, current_type) if has_fn_data else ""
    dev_html = generate_development_html(functions)
    integrated_html = generate_integrated_synthesis_html(functions, mbti_dims, big5_dims, current_type) if has_fn_data else ""

    CSS_PATH = SKILL_DIR / 'templates' / 'report-template.html'
    try:
        CSS = CSS_PATH.read_text(encoding='utf-8').split('<style>')[1].split('</style>')[0]
    except (FileNotFoundError, IndexError):
        # ponytail: minimal fallback — body text + container layout so report is readable
        CSS = """
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; background: #f5f7fa; color: #1d1d1f; line-height: 1.6; padding: 20px; }
        .container { max-width: 900px; margin: 0 auto; }
        .header { background: #fff; border-radius: 16px; padding: 28px; margin-bottom: 16px; border: 1px solid #e5e5ea; }
        .header-title { font-size: 24px; font-weight: 700; margin-bottom: 4px; }
        .header-subtitle { font-size: 13px; color: #86868b; }
        .section-title { font-size: 20px; font-weight: 700; color: #1d1d1f; margin-bottom: 12px; }
        .data-warning { background: #fef3cd; border-radius: 8px; padding: 12px; margin-bottom: 16px; font-size: 14px; color: #856404; }
        .evidence-empty { font-size: 13px; color: #aeaeb2; padding: 20px; text-align: center; }
        .scientific-note { background: #f0f4f8; border-radius: 12px; padding: 20px; margin-top: 16px; font-size: 13px; color: #555; line-height: 1.7; }
        .footer { text-align: center; padding: 20px; font-size: 12px; color: #aeaeb2; }
        """

    # Additional CSS for deep analysis sections
    DEEP_CSS = """
    /* Section Cards */
    .section-card { background: #fff; border-radius: 16px; padding: 28px; margin-bottom: 16px; border: 1px solid #e5e5ea; }
    .section-title { font-size: 20px; font-weight: 700; color: #1d1d1f; margin-bottom: 6px; }
    .section-subtitle { font-size: 13px; color: #86868b; margin-bottom: 20px; }
    
    /* Function Stack - Stack Row */
    .stack-row { display: flex; align-items: center; justify-content: center; gap: 8px; margin-bottom: 24px; flex-wrap: wrap; }
    .stack-level { text-align: center; padding: 12px 16px; border-radius: 12px; background: #f5f5f7; min-width: 100px; }
    .stack-level.dom { background: #e8f0fe; border: 1px solid #c6dafc; }
    .stack-level.aux { background: #f0eaff; border: 1px solid #d9c8fc; }
    .stack-level.ter { background: #fef3e2; border: 1px solid #fde6b8; }
    .stack-level.inf { background: #fee8e8; border: 1px solid #fcc; }
    .stack-level-label { font-size: 11px; color: #86868b; margin-bottom: 4px; }
    .stack-level-fn { font-size: 14px; font-weight: 600; color: #1d1d1f; margin-bottom: 2px; }
    .stack-level-obs { font-size: 11px; color: #86868b; }
    .stack-arrow { font-size: 18px; color: #aeaeb2; }
    
    /* Function Bars */
    .function-bars { margin-top: 16px; }
    .fn-bar-row { display: flex; align-items: center; gap: 8px; margin-bottom: 8px; }
    .fn-label { width: 110px; font-size: 12px; color: #1d1d1f; text-align: right; flex-shrink: 0; }
    .fn-axis { width: 50px; font-size: 10px; color: #aeaeb2; flex-shrink: 0; }
    .fn-bar-track { flex: 1; height: 16px; background: #f5f5f7; border-radius: 8px; overflow: hidden; }
    .fn-bar-fill { height: 100%; border-radius: 8px; transition: width 0.3s; }
    .fn-score { width: 30px; font-size: 12px; font-weight: 600; color: #1d1d1f; text-align: right; }
    .fn-count { width: 30px; font-size: 10px; color: #aeaeb2; }
    
    /* Axis Section */
    .axis-section { display: flex; gap: 16px; margin-bottom: 16px; }
    .axis-item { flex: 1; padding: 12px; background: #f5f5f7; border-radius: 12px; }
    .axis-label { font-size: 13px; color: #86868b; margin-bottom: 4px; }
    .axis-desc { font-size: 12px; color: #86868b; line-height: 1.5; }
    
    /* Grip Stress */
    .grip-card { background: #fafafa; border-radius: 12px; padding: 16px; }
    .grip-item { display: flex; gap: 12px; margin-bottom: 12px; align-items: flex-start; }
    .grip-label { font-size: 12px; font-weight: 600; color: #86868b; min-width: 60px; flex-shrink: 0; }
    .grip-value { font-size: 13px; color: #1d1d1f; line-height: 1.5; }
    .grip-note { margin-top: 12px; padding: 10px; background: #fef3e2; border-radius: 8px; font-size: 12px; color: #92400e; }
    
    /* Development */
    .dev-card { background: #fafafa; border-radius: 12px; padding: 16px; }
    .dev-stage { font-size: 18px; font-weight: 700; margin-bottom: 8px; }
    .dev-stage.monofunction { color: #f59e0b; }
    .dev-stage.bifunction { color: #3b82f6; }
    .dev-stage.balanced { color: #10b981; }
    .dev-stage.integrated { color: #8b5cf6; }
    .dev-desc { font-size: 13px; color: #86868b; margin-bottom: 12px; line-height: 1.6; }
    .dev-metrics { display: flex; gap: 16px; flex-wrap: wrap; }
    .dev-metrics span { font-size: 12px; color: #86868b; background: #f5f5f7; padding: 4px 10px; border-radius: 6px; }
    
    /* Synthesis */
    .synth-section { margin-bottom: 16px; padding-bottom: 16px; border-bottom: 1px solid #f0f0f0; }
    .synth-section:last-child { border-bottom: none; margin-bottom: 0; padding-bottom: 0; }
    .synth-label { font-size: 11px; font-weight: 600; color: #aeaeb2; text-transform: uppercase; letter-spacing: 0.5px; margin-bottom: 4px; }
    .synth-value { font-size: 16px; font-weight: 700; color: #1d1d1f; margin-bottom: 4px; }
    .synth-desc { font-size: 13px; color: #86868b; line-height: 1.6; }
    """

    html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>双框架人格画像 — MBTI + Big Five</title>
    <style>
{CSS}
{DEEP_CSS}
    </style>
</head>
<body>
    <div class="container">
        <!-- Header -->
        <div class="header">
            <div class="header-title">双框架人格画像</div>
            <div class="header-subtitle">MBTI + Big Five OCEAN | 基于行为信号观察的持续评估 | 生成于 {generated_date}</div>
            <div class="header-dual">
                <div class="header-mbti">
                    <div class="header-mbti-type">{current_type if type_is_valid else "????"}</div>
                    <div class="header-mbti-name">{type_name_en} {type_name_cn}</div>
                    <div class="header-mbti-conf">置信度: {type_confidence:.0%}</div>
                </div>
                <div class="header-big5">
                    <div class="header-big5-profile">{big5_profile_desc}</div>
                    <div class="header-big5-conf">Big Five 置信度: {big5_confidence:.0%}</div>
                </div>
            </div>
        </div>

        {data_warning}

        <!-- Radar Charts -->
        <div class="radar-section">
            <div class="radar-title">双框架雷达图</div>
            <div class="radar-grid">
                <div class="radar-item">
                    <div class="framework-badge badge-mbti">MBTI 四维度</div>
                    {mbti_radar}
                    <div class="radar-label">4维度菱形雷达 · 分数0-100 · 50=平衡</div>
                </div>
                <div class="radar-item">
                    <div class="framework-badge badge-big5">Big Five 五维度</div>
                    {big5_radar}
                    <div class="radar-label">5维度五边形雷达 · 分数0-100 · 低<35 / 中35-65 / 高>65</div>
                </div>
            </div>
        </div>

        <!-- Cross-Framework Comparison -->
        {comparison}

        <!-- MBTI Type Card -->
        <div class="framework-header">
            <span class="framework-badge badge-mbti">MBTI</span>
            <span class="framework-note">直觉型标签 · 便于自我理解和社交分享</span>
        </div>
        <div class="type-card">
            <div class="type-code">{current_type if type_is_valid else "????"}</div>
            <div class="type-name">{type_name_en} ({type_name_cn})</div>
            <div class="type-desc">{type_description}</div>
            {f'<div class="type-traits">{type_traits}</div>' if type_traits else ""}
            <div class="type-confidence-bar">
                <div class="type-confidence-fill" style="width:{type_confidence*100}%"></div>
            </div>
        </div>

        <!-- MBTI Dimension Breakdowns -->
        {mbti_cards}

        <!-- Big Five Section -->
        <div class="framework-header" style="margin-top:32px;">
            <span class="framework-badge badge-big5">Big Five OCEAN</span>
            <span class="framework-note">科学验证维度 · 基于因素分析的连续量表</span>
        </div>

        {big5_cards}

        <!-- Function Stack Analysis -->
        {function_stack_html}

        <!-- Grip Stress Profile -->
        {grip_stress_html}

        <!-- Development Signal -->
        {dev_html}

        <!-- Integrated Dual-Framework Synthesis -->
        {integrated_html}

        <!-- Observation Timeline -->
        <div class="timeline-section">
            <div class="timeline-title">近期行为观察</div>
            {obs_timeline}
        </div>

        <!-- Assessment History -->
        <div class="history-section">
            <div class="history-title">评估历史</div>
            {history_timeline}
        </div>

        <!-- Scientific Note -->
        <div class="scientific-note">
            <strong>关于双框架的科学说明：</strong><br>
            MBTI 基于 Jung 的心理类型理论，提供直觉型标签便于自我理解，但科学验证较弱（低重测信度、二分法强制归类）。<br>
            Big Five (OCEAN) 是学术界最广泛认可的人格框架，基于因素分析发现，连续量表而非二分法，跨文化验证，预测效度更强。<br>
            双框架同时呈现，互补使用：MBTI 用于直觉理解，Big Five 用于科学参考。Neuroticism（神经质）维度是 Big Five 独有的、MBTI 缺失的重要维度。<br>
            <em>此评估基于日常沟通中的行为信号观察，非临床心理学诊断。结果仅供自我认知参考。</em>
        </div>

        <!-- Footer -->
        <div class="footer">
            总观察数: {total_obs} | 创建日期: {created[:10] if created else "N/A"} | 最后更新: {last_updated[:10] if last_updated else "N/A"}
            <br>双框架人格画像 — MBTI + Big Five OCEAN | 基于日常沟通行为信号的持续评估
        </div>
    </div>
</body>
</html>'''
    return html


def infer_dominant_function(functions):
    """Infer the likely dominant function from function scores."""
    if not functions:
        return None, 0
    best_fn, best_score = None, 0
    for fn_key in ["Ni", "Ne", "Si", "Se", "Ti", "Te", "Fi", "Fe"]:
        data = functions.get(fn_key, {})
        score = data.get("score", 0)
        if score > best_score:
            best_score = score
            best_fn = fn_key
    return best_fn, best_score


def infer_function_stack(functions):
    """Attempt to infer function stack from observed function scores."""
    if not functions:
        return {}

    # Sort all functions by score descending
    fn_scores = []
    for fn_key in ["Ni", "Ne", "Si", "Se", "Ti", "Te", "Fi", "Fe"]:
        data = functions.get(fn_key, {})
        obs_count = len(data.get("observations", []))
        score = data.get("score", 0)
        if obs_count > 0:
            fn_scores.append((fn_key, score, obs_count))
    fn_scores.sort(key=lambda x: -x[1])

    if len(fn_scores) < 2:
        return {"incomplete": True}

    dominant = fn_scores[0][0]

    # Determine axis of dominant
    dom_axis = ""
    for axis_name, fns in [("Ni-Se", ["Ni", "Se", "Ne", "Si"]), ("Ne-Si", ["Ne", "Si", "Ni", "Se"]),
                            ("Ti-Fe", ["Ti", "Fe", "Te", "Fi"]), ("Fi-Te", ["Fi", "Te", "Ti", "Fe"])]:
        if dominant in fns[:2]:
            dom_axis = axis_name
            break

    # Find auxiliary: highest-scored function in an axis NOT containing the dominant
    perceiving_axes = {"Ni": "Ni-Se", "Ne": "Ne-Si", "Si": "Ne-Si", "Se": "Ni-Se"}
    judging_axes = {"Ti": "Ti-Fe", "Te": "Fi-Te", "Fi": "Fi-Te", "Fe": "Ti-Fe"}

    # Ponytail: simple axis-based auxiliary detection
    all_axes = set()
    if dominant in perceiving_axes:
        dom_fn_axis = perceiving_axes[dominant]
        aux_candidates = [("Ti", "Ti-Fe"), ("Te", "Fi-Te"), ("Fi", "Fi-Te"), ("Fe", "Ti-Fe")]
    else:
        dom_fn_axis = judging_axes[dominant]
        aux_candidates = [("Ni", "Ni-Se"), ("Ne", "Ne-Si"), ("Si", "Ne-Si"), ("Se", "Ni-Se")]

    auxiliary = None
    for fn_key, score, _ in fn_scores:
        if fn_key == dominant:
            continue
        if (dominant in perceiving_axes and fn_key not in perceiving_axes) or \
           (dominant not in perceiving_axes and fn_key in perceiving_axes):
            auxiliary = fn_key
            break

    # Infer tertiary (opposite of auxiliary in same family)
    tertiary_map = {"Te": "Fi", "Fi": "Te", "Ti": "Fe", "Fe": "Ti",
                    "Ni": "Se", "Se": "Ni", "Ne": "Si", "Si": "Ne"}
    tertiary = tertiary_map.get(auxiliary, "") if auxiliary else ""

    # Infer inferior (opposite of dominant in same family)
    inferior = tertiary_map.get(dominant, "")

    return {
        "dominant": dominant,
        "auxiliary": auxiliary or "insufficient_data",
        "tertiary": tertiary or "insufficient_data",
        "inferior": inferior or "insufficient_data",
        "dom_axis": dom_fn_axis if dominant in perceiving_axes else (judging_axes.get(dominant, "")),
        "incomplete": len(fn_scores) < 2
    }


def generate_function_stack_html(functions):
    """Generate function stack analysis section HTML."""
    if not functions:
        return '<div class="section-card"><div class="section-title">功能堆栈分析</div><div class="evidence-empty">尚无认知功能观察数据。功能分析需要明确识别用户所使用的8个认知功能（Ni, Ne, Si, Se, Ti, Te, Fi, Fe）。</div></div>'

    fn_scores = {}
    has_data = False
    for fn_key in ["Ni", "Ne", "Si", "Se", "Ti", "Te", "Fi", "Fe"]:
        data = functions.get(fn_key, {})
        obs_count = len(data.get("observations", []))
        score = data.get("score", 0)
        fn_scores[fn_key] = {"score": score, "count": obs_count}
        if obs_count > 0:
            has_data = True

    if not has_data:
        return '<div class="section-card"><div class="section-title">功能堆栈分析</div><div class="evidence-empty">尚无认知功能观察数据。</div></div>'

    stack = infer_function_stack(functions)
    dom_fn, dom_score = infer_dominant_function(functions)

    # Perceiving axis analysis
    ni_score = fn_scores.get("Ni", {}).get("score", 0)
    ne_score = fn_scores.get("Ne", {}).get("score", 0)
    si_score = fn_scores.get("Si", {}).get("score", 0)
    se_score = fn_scores.get("Se", {}).get("score", 0)
    ni_ne_axis = "Ni-Se" if ni_score >= ne_score else "Ne-Si"

    # Judging axis analysis
    ti_score = fn_scores.get("Ti", {}).get("score", 0)
    te_score = fn_scores.get("Te", {}).get("score", 0)
    fi_score = fn_scores.get("Fi", {}).get("score", 0)
    fe_score = fn_scores.get("Fe", {}).get("score", 0)
    ti_te_scores = [("Ti", ti_score), ("Te", te_score)]
    fi_fe_scores = [("Fi", fi_score), ("Fe", fe_score)]
    max_t = max(ti_score, te_score)
    max_f = max(fi_score, fe_score)
    chosen_judging = "Fi-Te" if max_f >= max_t else "Ti-Fe"

    # Function bar chart SVG
    bar_html = '<div class="function-bars">'
    fn_colors = {
        "Ni": "#3b82f6", "Ne": "#6366f1", "Si": "#f59e0b", "Se": "#ef4444",
        "Ti": "#10b981", "Te": "#059669", "Fi": "#8b5cf6", "Fe": "#ec4899"
    }
    fn_axis = {
        "Ni": "Ni-Se", "Ne": "Ne-Si", "Si": "Ne-Si", "Se": "Ni-Se",
        "Ti": "Ti-Fe", "Te": "Fi-Te", "Fi": "Fi-Te", "Fe": "Ti-Fe"
    }
    fn_names = {
        "Ni": "Ni 内倾直觉", "Ne": "Ne 外倾直觉", "Si": "Si 内倾感觉", "Se": "Se 外倾感觉",
        "Ti": "Ti 内倾思考", "Te": "Te 外倾思考", "Fi": "Fi 内倾情感", "Fe": "Fe 外倾情感"
    }
    sorted_fns = sorted(fn_scores.keys(), key=lambda k: -fn_scores[k]["score"])
    for fn_key in sorted_fns:
        info = fn_scores[fn_key]
        bar_width = max(info["score"], 5)  # min 5px
        color = fn_colors.get(fn_key, "#888")
        axis_label = fn_axis.get(fn_key, "")
        name = fn_names.get(fn_key, fn_key)
        bar_html += f'''
        <div class="fn-bar-row">
            <span class="fn-label">{name}</span>
            <span class="fn-axis">{axis_label}</span>
            <div class="fn-bar-track">
                <div class="fn-bar-fill" style="width:{bar_width}%;background:{color}"></div>
            </div>
            <span class="fn-score">{info["score"]}</span>
            <span class="fn-count">{info["count"]}条</span>
        </div>'''
    bar_html += '</div>'

    # Stack display
    stack_html = ""
    if not stack.get("incomplete"):
        dom_name = fn_names.get(stack["dominant"], stack["dominant"])
        aux_name = fn_names.get(stack["auxiliary"], stack["auxiliary"])
        ter_name = fn_names.get(stack["tertiary"], stack["tertiary"])
        inf_name = fn_names.get(stack["inferior"], stack["inferior"])

        stack_html = f'''
        <div class="stack-row">
            <div class="stack-level dom">
                <div class="stack-level-label">Dominant (主导)</div>
                <div class="stack-level-fn">{dom_name}</div>
                <div class="stack-level-obs">分数: {fn_scores.get(stack["dominant"], {}).get("score", 0)}</div>
            </div>
            <div class="stack-arrow">→</div>
            <div class="stack-level aux">
                <div class="stack-level-label">Auxiliary (辅助)</div>
                <div class="stack-level-fn">{aux_name}</div>
                <div class="stack-level-obs">分数: {fn_scores.get(stack["auxiliary"], {}).get("score", 0)}</div>
            </div>
            <div class="stack-arrow">→</div>
            <div class="stack-level ter">
                <div class="stack-level-label">Tertiary (第三)</div>
                <div class="stack-level-fn">{ter_name}</div>
                <div class="stack-level-obs">分数: {fn_scores.get(stack["tertiary"], {}).get("score", 0)}</div>
            </div>
            <div class="stack-arrow">→</div>
            <div class="stack-level inf">
                <div class="stack-level-label">Inferior (劣势)</div>
                <div class="stack-level-fn">{inf_name}</div>
                <div class="stack-level-obs">分数: {fn_scores.get(stack["inferior"], {}).get("score", 0)}</div>
            </div>
        </div>'''
    else:
        stack_html = '<div class="evidence-empty">数据不足以推断完整功能堆栈。需要至少2个不同功能的清晰观察。</div>'

    # Axis analysis
    axis_html = f'''
    <div class="axis-section">
        <div class="axis-item">
            <div class="axis-label">感知轴: <strong>{ni_ne_axis}</strong></div>
            <div class="axis-desc">
                {"Ni-Se轴: 关注时间深度和时间轨迹，倾向收敛于单一洞察" if "Ni" in ni_ne_axis else "Ne-Si轴: 关注可能性和经验对照，倾向发散探索"}
            </div>
        </div>
        <div class="axis-item">
            <div class="axis-label">判断轴: <strong>{chosen_judging}</strong></div>
            <div class="axis-desc">
                {"Fi-Te轴: 以内在价值观驱动，用外部效率执行" if "Fi" in chosen_judging else "Ti-Fe轴: 以内在逻辑驱动，关注外部和谐"}
            </div>
        </div>
    </div>'''

    html = f'''
    <div class="section-card">
        <div class="section-title">功能堆栈分析</div>
        <div class="section-subtitle">基于8个认知功能的观察数据推断驱动行为的内在机制</div>
        {stack_html}
        {axis_html}
        {bar_html}
    </div>'''
    return html


def generate_grip_stress_html(functions, big5_dims, current_type):
    """Generate grip stress profile HTML."""
    dom_fn, _ = infer_dominant_function(functions)
    n_score = big5_dims.get("N", {}).get("score", 50) if big5_dims else 50

    if not dom_fn:
        return '<div class="section-card"><div class="section-title">压力反应画像</div><div class="evidence-empty">数据不足，无法生成压力反应分析。需要识别主导功能后才能分析压力下的劣等功能掌控行为。</div></div>'

    grip_map = {
        "Ni": {"grip": "Se", "behavior": "冲动刺激寻求：过度消费、冒险行为、感官沉溺",
               "trigger": "当未来愿景被阻塞、目标长期无法实现、或过度自律后反弹",
               "desc": "Ni主导者在压力下被Se掌控，表现为一反常态的冲动和感官追求。平时克制、有远见的人突然变得放纵、短视。"},
        "Ne": {"grip": "Si", "behavior": "强迫性过去沉浸：反复回想旧事、固守刻板日程、身体主诉",
               "trigger": "当可能性太多而无法处理、创意被否定、或长期缺乏方向感",
               "desc": "Ne主导者在压力下被Si掌控，表现为一反常态的执着于细节和过去。平时开放、发散的人突然变得固执于琐事。"},
        "Si": {"grip": "Ne", "behavior": "灾难化思考：想象所有可能出错的情景，被多重可能性淹没",
               "trigger": "当熟悉的系统崩溃、惯例被打破、或面临无法控制的变革",
               "desc": "Si主导者在压力下被Ne掌控，表现为对多种负面可能性的灾难化想象。平时可靠、稳定的人突然充满焦虑性担忧。"},
        "Se": {"grip": "Ni", "behavior": "阴暗单点固着：认为一个负面结果是不可避免的，无法转换视角",
               "trigger": "当当前选择被阻塞、感到被困住无法行动",
               "desc": "Se主导者在压力下被Ni掌控，表现为对单一负面未来的固执信念。平时灵活、适应性强的人突然变得无法变通。"},
        "Ti": {"grip": "Fe", "behavior": "情绪爆发：不合时宜的情感宣泄、绝望地寻求社交认可",
               "trigger": "当逻辑系统被证明错误、长期社交孤立",
               "desc": "Ti主导者在压力下被Fe掌控，表现为一反常态的情绪化和社交需求。平时冷静、分析的人突然情绪失控。"},
        "Te": {"grip": "Fi", "behavior": "价值观崩溃：感到深深不被欣赏、道德愤怒、压抑情绪爆发",
               "trigger": "当目标被阻塞、努力长期未被认可",
               "desc": "Te主导者在压力下被Fi掌控，表现为对个人价值被忽视的强烈情绪反应。平时高效、不动声色的人突然爆发情绪。"},
        "Fi": {"grip": "Te", "behavior": "过度控制：微观管理、苛刻规则执行、武断评判他人",
               "trigger": "当核心价值观被侵犯、失去自主权",
               "desc": "Fi主导者在压力下被Te掌控，表现为一反常态的严厉控制和规则强加。平时温和、灵活的人突然变得专断。"},
        "Fe": {"grip": "Ti", "behavior": "冷漠撤退：情感抽离、尖锐逻辑批判、拒绝社交义务",
               "trigger": "当社交和谐被不可逆破坏、长期人际耗竭",
               "desc": "Fe主导者在压力下被Ti掌控，表现为冷漠、疏离和尖锐的批判。平时温暖、关怀的人突然变得冷淡和刻薄。"},
    }

    grip_info = grip_map.get(dom_fn)
    if not grip_info:
        return '<div class="section-card"><div class="section-title">压力反应画像</div><div class="evidence-empty">无法识别主导功能，不能生成压力分析。</div></div>'

    # Determine N-based contextualization
    if n_score > 65:
        n_note = "高神经质分数（N={}）表明用户本身情绪敏感性较高，压力反应可能更频繁、更强烈。建议关注压力管理和情绪调节策略。".format(n_score)
    elif n_score < 35:
        n_note = "低神经质分数（N={}）表明用户基线情绪稳定，压力反应较少见。但当压力反应确实出现时，可能意味着压力程度已经非常高。".format(n_score)
    else:
        n_note = "中等神经质分数（N={}）表明情绪稳定性在正常范围。压力反应可能在特定条件下出现。".format(n_score)

    html = f'''
    <div class="section-card">
        <div class="section-title">压力反应画像</div>
        <div class="section-subtitle">基于{dom_fn}主导功能的劣等功能掌控分析（Grip Analysis）</div>
        <div class="grip-card">
            <div class="grip-item">
                <span class="grip-label">压力类型</span>
                <span class="grip-value">{dom_fn} → {grip_info["grip"]}掌控</span>
            </div>
            <div class="grip-item">
                <span class="grip-label">典型行为</span>
                <span class="grip-value">{grip_info["behavior"]}</span>
            </div>
            <div class="grip-item">
                <span class="grip-label">触发场景</span>
                <span class="grip-value">{grip_info["trigger"]}</span>
            </div>
            <div class="grip-item">
                <span class="grip-label">机制说明</span>
                <span class="grip-value">{grip_info["desc"]}</span>
            </div>
            <div class="grip-note">{n_note}</div>
        </div>
    </div>'''
    return html


def generate_development_html(functions):
    """Generate type development stage analysis HTML."""
    if not functions:
        return ''

    fn_counts = {}
    for fn_key in ["Ni", "Ne", "Si", "Se", "Ti", "Te", "Fi", "Fe"]:
        data = functions.get(fn_key, {})
        count = len(data.get("observations", []))
        score = data.get("score", 0)
        if count > 0:
            fn_counts[fn_key] = {"count": count, "score": score}

    total_fn_obs = sum(v["count"] for v in fn_counts.values())
    if total_fn_obs < 5:
        return ''

    # Find dominant + auxiliary
    sorted_fns = sorted(fn_counts.keys(), key=lambda k: -fn_counts[k]["score"])
    if len(sorted_fns) < 2:
        return ''

    dominant = sorted_fns[0]
    aux_candidates = [f for f in sorted_fns[1:] if f != dominant]

    # Determine stage
    dom_score = fn_counts[dominant]["score"]
    aux_score = fn_counts[aux_candidates[0]]["score"] if aux_candidates else 0
    has_tertiary = len(sorted_fns) >= 3 and fn_counts[sorted_fns[2]]["score"] > 20
    has_inferior = len(sorted_fns) >= 4 and fn_counts[sorted_fns[3]]["score"] > 10

    if dom_score > 50 and aux_score > 30 and has_inferior:
        stage = "Integrated (整合期)"
        phase_desc = "主导和辅助功能均已成熟，第三功能和劣等功能开始可访问。表现为灵活适应不同情境，能综合运用多种认知模式。"
        phase = "integrated"
    elif dom_score > 50 and aux_score > 30:
        stage = "Balanced (平衡期)"
        phase_desc = "主导功能成熟稳定，辅助功能已良好发展。能有效切换两种认知模式。"
        phase = "balanced"
    elif dom_score > 50 and aux_score > 15:
        stage = "Bifunction (双功能期)"
        phase_desc = "主导功能已稳固，辅助功能正在发展但不稳定。特定情境下能使用辅助功能，压力下易退回主导。"
        phase = "bifunction"
    else:
        stage = "Monofunction (单功能期)"
        phase_desc = "主要依赖主导功能，辅助功能尚在发展初期。通常在20-30岁之间，类型特征明显但可能存在偏科。"
        phase = "monofunction"

    html = f'''
    <div class="section-card">
        <div class="section-title">类型发展信号</div>
        <div class="section-subtitle">基于观察数据的功能成熟度分析</div>
        <div class="dev-card">
            <div class="dev-stage {phase}">{stage}</div>
            <div class="dev-desc">{phase_desc}</div>
            <div class="dev-metrics">
                <span>主导功能: {sorted_fns[0]} ({dom_score})</span>
                {"<span>辅助功能: {}({})</span>".format(aux_candidates[0], aux_score) if aux_candidates else ""}
                {f'<span>第三功能: {sorted_fns[2]} ({fn_counts[sorted_fns[2]]["score"]})</span>' if has_tertiary else ""}
            </div>
        </div>
    </div>'''
    return html


def generate_integrated_synthesis_html(functions, mbti_dims, big5_dims, current_type):
    """Generate integrated dual-framework synthesis HTML."""
    dom_fn, dom_score = infer_dominant_function(functions)
    if not dom_fn:
        return ''

    # Determine axes
    perceiving_fns = {"Ni": "Ni-Se", "Ne": "Ne-Si", "Si": "Ne-Si", "Se": "Ni-Se"}
    judging_fns = {"Ti": "Ti-Fe", "Te": "Fi-Te", "Fi": "Fi-Te", "Fe": "Ti-Fe"}

    per_axis = perceiving_fns.get(dom_fn, "?")
    jud_axis = judging_fns.get(dom_fn, "?")
    # Actually need the auxiliary
    stack = infer_function_stack(functions)
    aux_fn = stack.get("auxiliary", "")
    if aux_fn in perceiving_fns:
        per_axis = perceiving_fns[aux_fn]
    elif aux_fn in judging_fns:
        jud_axis = judging_fns[aux_fn]
    # If dom is perceiving, aux is judging and vice versa
    if dom_fn in perceiving_fns and aux_fn:
        jud_axis = judging_fns.get(aux_fn, jud_axis)
    elif dom_fn in judging_fns and aux_fn:
        per_axis = perceiving_fns.get(aux_fn, per_axis)

    # Big5 scores
    o_score = big5_dims.get("O", {}).get("score", 50)
    c_score = big5_dims.get("C", {}).get("score", 50)
    e_score = big5_dims.get("E", {}).get("score", 50)
    a_score = big5_dims.get("A", {}).get("score", 50)
    n_score = big5_dims.get("N", {}).get("score", 50)

    # Core engine description
    fn_names = {"Ni": "Ni内倾直觉", "Ne": "Ne外倾直觉", "Si": "Si内倾感觉", "Se": "Se外倾感觉",
                "Ti": "Ti内倾思考", "Te": "Te外倾思考", "Fi": "Fi内倾情感", "Fe": "Fe外倾情感"}
    dom_name = fn_names.get(dom_fn, dom_fn)
    aux_name = fn_names.get(aux_fn, aux_fn) if aux_fn else "?"

    # Generate one-sentence core engine
    engine_sentences = {
        ("Ni", "Te"): "收敛视野 + 系统执行 — 看到事物的发展方向，然后用最优化的方式到达那里。",
        ("Ni", "Fe"): "深度洞察 + 人际关怀 — 感知未来的同时关注对人们的影响。",
        ("Ne", "Ti"): "发散探索 + 逻辑分析 — 看到所有可能性，然后用逻辑梳理出哪些站得住脚。",
        ("Ne", "Fi"): "可能性挖掘 + 价值导航 — 探索多种可能性，从中找到符合内在意义的路径。",
        ("Si", "Te"): "经验积淀 + 可靠执行 — 基于已验证的经验，用最可靠的方式执行。",
        ("Si", "Fe"): "传统维护 + 团队关怀 — 确保既有的好方法得以延续，照顾到每个人的感受。",
        ("Se", "Ti"): "当下感知 + 机制解构 — 敏锐捕捉现实细节，分析其运作规律。",
        ("Se", "Fi"): "沉浸体验 + 真实表达 — 活在当下，用行动表达真实的自我。",
    }
    engine_key = (dom_fn, aux_fn)
    engine_fallback = "{} + {} — 结合这两种认知功能形成独特的处理模式。".format(dom_name, aux_name)
    engine_desc = engine_sentences.get(engine_key, engine_fallback)

    # Perceiving description
    if "Ni" in per_axis:
        per_desc = "倾向于从大量信息中提取一个核心模式或趋势。"
        if o_score > 65:
            per_desc += " Big Five高开放性（O={}）增强了这种深度感知：不仅是找规律，而且是开放地接收新信息来验证或修正这个规律。".format(o_score)
        elif o_score < 35:
            per_desc += " Big Five低开放性（O={}）意味着这种模式识别更多基于已有经验而非新信息探索。".format(o_score)
    elif "Ne" in per_axis:
        per_desc = "倾向于探索多种可能性和跨领域连接。"
        if o_score > 65:
            per_desc += " Big Five高开放性（O={}）进一步放大了这一倾向：对新想法和非常规可能性的兴趣异常强烈。".format(o_score)
        elif o_score < 35:
            per_desc += " Big Five低开放性（O={}）可能意味着连接更多发生在熟悉的领域内。".format(o_score)
    else:
        per_desc = "感知模式待定。需要在更多情境中观察信息处理方式。"

    # Judging description
    if "Ti" in jud_axis:
        jud_desc = "以内部逻辑一致性为判断标准。"
        if a_score < 35:
            jud_desc += " Big Five低宜人性（A={}）增强了独立判断倾向：不回避因逻辑结论而产生的分歧。".format(a_score)
        elif a_score > 65:
            jud_desc += " Big Five高宜人性（A={}）意味着即使坚持逻辑标准也会注意方式方法。".format(a_score)
    elif "Fi" in jud_axis:
        jud_desc = "以个人内在价值观为判断标准。"
        if a_score < 35:
            jud_desc += " Big Five低宜人性（A={}）强化了原则的坚定性：不容易为了和谐而妥协价值观。".format(a_score)
        elif a_score > 65:
            jud_desc += " Big Five高宜人性（A={}）意味着价值观中包含了对他人的深切关怀。".format(a_score)
    else:
        jud_desc = "判断模式待定。"

    # Stress profile
    grip_map = {"Ni": "Se掌控（冲动寻求）", "Ne": "Si掌控（过去沉溺）", "Si": "Ne掌控（灾难化）",
                "Se": "Ni掌控（单点固着）", "Ti": "Fe掌控（情绪爆发）", "Te": "Fi掌控（价值崩溃）",
                "Fi": "Te掌控（过度控制）", "Fe": "Ti掌控（冷漠撤退）"}
    grip_type = grip_map.get(dom_fn, "未知")
    n_stress = "高神经质（N={}）→ 压力反应更频繁、更明显。".format(n_score) if n_score > 65 else \
               "低神经质（N={}）→ 压力反应较少见，但出现时可能意味压力很大。".format(n_score) if n_score < 35 else \
               "中等神经质（N={}）→ 压力反应在特定条件下出现。".format(n_score)

    # Irreducible tension
    tensions = {
        "Ni-Se": "Ni-Se轴的固有张力：你既需要从长远的模式判断中获得确定性（Ni），又需要直面当下的现实（Se）。当两者失衡时，要么沉迷于未来蓝图而忽视当下的执行细节，要么被眼前琐事淹没而失去方向感。",
        "Ne-Si": "Ne-Si轴的固有张力：你既渴望探索所有可能性（Ne），又需要从过去的经验中找到立足点（Si）。当两者失衡时，要么想法太多却无法落地，要么因循守旧而错过了新的可能性。",
        "Ti-Fe": "Ti-Fe轴的固有张力：你既追求逻辑的严谨和系统的一致性（Ti），又希望不伤害人际关系和群体和谐（Fe）。当两者失衡时，要么因坚持正确而得罪人，要么为维护和谐而压抑真相。",
        "Fi-Te": "Fi-Te轴的固有张力：你既需要按自己的价值观行事（Fi），又需要在外部的效率和标准中证明自己（Te）。当两者失衡时，要么坚持原则但效率低下，要么高效运转却感到迷失了自我。",
    }
    primary_tension = tensions.get(per_axis, "") + " " + tensions.get(jud_axis, "")

    html = f'''
    <div class="section-card">
        <div class="section-title">双框架整合分析</div>
        <div class="section-subtitle">将MBTI功能分析与Big Five维度分数融合为统一的叙事性画像</div>

        <div class="synth-section">
            <div class="synth-label">核心引擎 Core Engine</div>
            <div class="synth-value">{dom_name} + {aux_name}</div>
            <div class="synth-desc">{engine_desc}</div>
        </div>

        <div class="synth-section">
            <div class="synth-label">信息处理 Information Processing</div>
            <div class="synth-desc">{per_desc}</div>
        </div>

        <div class="synth-section">
            <div class="synth-label">决策模式 Decision Making</div>
            <div class="synth-desc">{jud_desc}</div>
        </div>

        <div class="synth-section">
            <div class="synth-label">压力特征 Stress Profile</div>
            <div class="synth-desc">{dom_fn}主导下的压力反应类型: <strong>{grip_type}</strong><br>{n_stress}</div>
        </div>

        <div class="synth-section">
            <div class="synth-label">固有张力 Irreducible Tension</div>
            <div class="synth-desc">{primary_tension}</div>
        </div>
    </div>'''
    return html


def main():
    """Main entry: parse args → load profile → generate HTML → write file."""
    parser = argparse.ArgumentParser(description="Generate dual-framework personality profile HTML report")
    parser.add_argument("--profile", default=DEFAULT_PROFILE, help="Path to mbti-profile.json")
    parser.add_argument("--output", default=None, help="Path to output HTML file")
    args = parser.parse_args()

    profile = load_profile(args.profile)

    if profile is None:
        html = generate_no_data_html()
    else:
        profile = migrate_v1_to_v2(profile)
        html = generate_html(profile)

    # Determine output path: CLI arg > profile metadata > Desktop default
    if args.output:
        output_path = args.output
    else:
        meta = (profile or {}).get("metadata", {})
        user_path = meta.get("report_output_dir", None)
        if user_path:
            date_subdir = datetime.now().strftime("%Y-%m-%d")
            output_path = str(Path(user_path) / date_subdir / "mbti-report.html")
        else:
            output_path = str(DEFAULT_OUTPUT_DIR / "mbti-report.html")

    output_dir = os.path.dirname(output_path)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"Report generated: {output_path}")


if __name__ == "__main__":
    main()
