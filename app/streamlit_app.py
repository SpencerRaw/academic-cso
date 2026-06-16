"""策士 (Academic CSO) — 学术策略官 Streamlit 仪表盘

对标 Sakana AI Marlin 的学术战略分析工具。
五阶段流程：画像 → 格局 → 竞争 → Niche → 路线图
"""

import streamlit as st
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from cso.models import (
    CareerStage, ResearcherProfile, SkillItem, Publication, Resource,
    LandscapeMap, Subfield, TrendDirection,
    Competitor, CompetitiveLandscape, RiskLevel,
    NicheScore, CandidateNiche, NicheRanking,
    StrategicRoadmap, Milestone,
)
from cso.profile import ResearcherProfileBuilder
from cso.landscape import LandscapeMapper
from cso.competitor import CompetitiveIntelligence
from cso.niche import NicheAnalyzer
from cso.roadmap import RoadmapBuilder

st.set_page_config(
    page_title="策士 · Academic CSO",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Sidebar ────────────────────────────────────────────
with st.sidebar:
    st.title("🎯 策士")
    st.caption("Academic CSO — 学术策略官")
    st.markdown("---")
    phase = st.radio(
        "分析阶段",
        ["📋 画像", "🗺️ 格局", "🏇 竞争", "🎯 Niche", "🛤️ 路线图", "📊 完整报告"],
        index=0,
    )
    st.markdown("---")
    st.caption("对标 Sakana AI Marlin — Virtual CSO")
    st.caption("v1.0.0 · MIT License")
    st.caption("学术版：选题之前，先选战场")


# ── Phase 1: Profile ───────────────────────────────────
if "📋 画像" in phase:
    st.title("📋 Phase 1: 研究者画像")
    st.markdown('*「我是谁，我能做什么」—— 构建研究者的完整战略画像*')

    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("姓名", "Researcher")
        career = st.selectbox(
            "职业阶段",
            [s.value for s in CareerStage],
            index=2,  # phd_mid
        )
        institution = st.text_input("机构", "University / Research Institute")
        lab = st.text_input("实验室/课题组", "Lab name")

    with col2:
        academic_id = st.text_input("学术身份", "AI + Domain Science + Multi-Agent Systems")
        post_phd = st.text_input("博士毕业后目标", "Postdoc / Industry / Startup")
        desired_id = st.text_input("希望被记住为", "Redefining research with AI agents")
        hours = st.slider("每周可用时间", 10, 80, 40)

    st.markdown("---")
    st.subheader("技术能力")

    skill_cols = st.columns(3)
    skills_data = []
    default_skills = [
        ("Molecular Dynamics (GROMACS)", 8, 3),
        ("Machine Learning (PyTorch)", 8, 5),
        ("AI Agent Architecture", 9, 2),
        ("Scientific Python", 8, 6),
        ("Literature Mining", 7, 2),
        ("Domain Science", 6, 2),
    ]
    for i, (sname, prof, yrs) in enumerate(default_skills):
        with skill_cols[i % 3]:
            st.text(f"{sname}: {prof}/10 ({yrs}yr)")

    st.markdown("---")
    st.subheader("发表记录")

    pub_data = [
        ("Manuscript A (Foundation Model)", "—", 2026, 0, True),
        ("Manuscript B (MD Acceleration)", "—", 2026, True),
    ]
    pub_df = {"标题": [], "期刊": [], "年份": [], "引用": [], "一作": []}
    for title, journal, year, citations, first in pub_data:
        pub_df["标题"].append(title)
        pub_df["期刊"].append(journal)
        pub_df["年份"].append(year)
        pub_df["引用"].append(citations)
        pub_df["一作"].append("✅" if first else "")
    st.dataframe(pub_df, use_container_width=True)

    st.markdown("---")
    st.subheader("资源与约束")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("**设备/数据**")
        st.markdown("- Local workstation + remote server")
        st.markdown("- MD trajectory dataset")
        st.markdown("- Domain-specific database")
    with c2:
        st.markdown("**合作者**")
        st.markdown("- Collaborator A (Domain Expert)")
        st.markdown("- Collaborator B (Methods)")
        st.markdown("- Collaborator C (Theory)")
    with c3:
        st.markdown("**约束**")
        st.markdown("- Graduation: 2 top-journal papers")
        st.markdown("- Advisor preference: computational")
        st.markdown("- Funding: TBD")

    if st.button("📋 保存画像", type="primary"):
        st.success("画像已保存（模拟）")


# ── Phase 2: Landscape ─────────────────────────────────
elif "🗺️ 格局" in phase:
    st.title("🗺️ Phase 2: 领域格局扫描")
    st.markdown('*「领域里有什么、什么在涨、什么在退」—— 对标 Marlin 的长时间自主检索*')

    domain = st.text_input("目标领域", "AI4S (AI for Science) + Carbon Dots + Multi-Agent Systems")

    # Mock landscape data
    subfields = [
        {"name": "CD Foundation Model", "state": "open", "hotness": 9.0, "trend": "📈 rising", "barrier": "GPU cluster + 10K papers", "venue": "arXiv/NeurIPS"},
        {"name": "膜-肽MD加速框架", "state": "open", "hotness": 7.5, "trend": "📈 rising", "barrier": "MD expertise + GPU", "venue": "JCTC/JCP"},
        {"name": "Autonomous Research Agents", "state": "open", "hotness": 9.5, "trend": "📈 rising", "barrier": "Agent architecture expertise", "venue": "Nature/NeurIPS"},
        {"name": "碳点焦亡机制", "state": "partially_solved", "hotness": 6.0, "trend": "📊 stable", "barrier": "Wet lab + 细胞实验", "venue": "ACS Nano/JACS"},
        {"name": "LNP/mRNA递送", "state": "partially_solved", "hotness": 8.0, "trend": "📈 rising", "barrier": "湿实验 + 动物模型", "venue": "Nature Biotech"},
        {"name": "Self-improving AI Agents", "state": "open", "hotness": 8.5, "trend": "📈 rising", "barrier": "Agent engineering", "venue": "NeurIPS/ICML"},
        {"name": "蛋白质ML筛选", "state": "open", "hotness": 7.0, "trend": "📊 stable", "barrier": "GPU + 蛋白质数据", "venue": "Nature Methods"},
    ]

    st.markdown("### 方向谱系")
    df_data = []
    for sf in subfields:
        df_data.append({
            "子方向": sf["name"],
            "状态": sf["state"],
            "热度": f"{sf['hotness']}/10",
            "趋势": sf["trend"],
            "顶刊出现": "✅" if sf["hotness"] > 7.0 else "⚠️",
            "进入壁垒": sf["barrier"],
        })
    st.dataframe(df_data, use_container_width=True, hide_index=True)

    st.markdown("---")
    st.subheader("热度 vs 竞争度矩阵")
    st.caption("理想位置：右上（高热度 + 低竞争）。但右上通常拥挤——找冷门但有独占优势的方向。")

    # Simple scatter using st.metric
    cols = st.columns(4)
    for i, sf in enumerate(subfields[:4]):
        with cols[i]:
            st.metric(
                sf["name"],
                f"热度 {sf['hotness']}/10",
                delta=sf["trend"],
            )

    st.markdown("---")
    st.subheader("进入壁垒评估")
    st.info(
        "⚡ **关键洞察**: 你的核心优势在计算端（MD + ML + Agent）— "
        "涉及湿实验的方向需要合作者。优先评估纯计算或计算主导的方向。"
    )


# ── Phase 3: Competition ───────────────────────────────
elif "🏇 竞争" in phase:
    st.title("🏇 Phase 3: 竞争情报")
    st.markdown('*「谁在做，他们有多快，你的窗口期有多长」*')

    competitors = [
        {"name": "Google DeepMind", "pi": "—", "subfield": "AI4S Foundation Models", "pubs": 5, "preprints": 2, "approach": "GNN + Diffusion", "blind": "碳点领域知识", "risk": "🔴 HIGH"},
        {"name": "MIT Jameel Clinic", "pi": "Barzilay", "subfield": "AI4S Drug Discovery", "pubs": 4, "preprints": 1, "approach": "GNN + LLM", "blind": "材料+生物交叉", "risk": "🟡 MEDIUM"},
        {"name": "Sakana AI", "pi": "—", "subfield": "Autonomous Research Agents", "pubs": 3, "preprints": 2, "approach": "AB-MCTS + Multi-LLM", "blind": "学术niche深度", "risk": "🔴 HIGH"},
        {"name": "上海交大", "pi": "—", "subfield": "碳点光动力", "pubs": 6, "preprints": 0, "approach": "实验主导", "blind": "计算建模", "risk": "🟡 MEDIUM"},
        {"name": "Stanford", "pi": "—", "subfield": "Self-improving Agents", "pubs": 2, "preprints": 3, "approach": "RL-based", "blind": "科研场景落地", "risk": "🟡 MEDIUM"},
    ]

    comp_data = []
    for c in competitors:
        comp_data.append({
            "研究组": f"{c['name']} ({c['pi']})",
            "方向": c["subfield"],
            "近期发表": c["pubs"],
            "预印本": c["preprints"],
            "技术路线": c["approach"],
            "盲区": c["blind"],
            "Scoop风险": c["risk"],
        })
    st.dataframe(comp_data, use_container_width=True, hide_index=True)

    st.markdown("---")
    st.subheader("Scoop 风险矩阵")

    risk_cols = st.columns(3)
    with risk_cols[0]:
        st.error("🔴 HIGH RISK")
        st.markdown("- AI4S Foundation Models")
        st.markdown("- Autonomous Research Agents")
        st.markdown("*行动: 加速或差异化*")
    with risk_cols[1]:
        st.warning("🟡 MEDIUM RISK")
        st.markdown("- Self-improving Agents")
        st.markdown("- 碳点光动力")
        st.markdown("*行动: 监控 + 准备预案*")
    with risk_cols[2]:
        st.success("🟢 LOW RISK")
        st.markdown("- 膜-肽MD加速（niche）")
        st.markdown("- CD + Agent交叉（独特）")
        st.markdown("*行动: 推进*")

    st.markdown("---")
    st.info(
        "🛡️ **竞争策略**: Sakana 做通用 agent，你做学术 niche agent。"
        "他们做平台，你做垂直——这不是直接竞争，是生态位分化。"
    )


# ── Phase 4: Niche Ranking ─────────────────────────────
elif "🎯 Niche" in phase:
    st.title("🎯 Phase 4: Niche 识别与排序")
    st.markdown('*「哪个空白是我能赢的」—— 多维度评分 + 风险调整*')

    niches_data = [
        {"name": "MD Acceleration Framework", "novelty": 9, "feasibility": 8, "impact": 7, "exclusivity": 9, "competition": 8, "extensibility": 7, "funding": 6, "risk_adj": "85", "gap": "method_gap", "why": "MD+ML dual expertise + theory collaborator + unique dataset"},
        {"name": "CD Foundation Model", "novelty": 8, "feasibility": 7, "impact": 9, "exclusivity": 7, "competition": 6, "extensibility": 8, "funding": 7, "risk_adj": "80", "gap": "data_gap", "why": "CD领域知识 + Unsloth训练能力 + 数据库"},
        {"name": "Autonomous Research Agent (学术版)", "novelty": 8, "feasibility": 8, "impact": 9, "exclusivity": 6, "competition": 5, "extensibility": 9, "funding": 8, "risk_adj": "78", "gap": "application_gap", "why": "Agent架构能力 + 学术场景深度理解"},
        {"name": "Self-improving Agent for Science", "novelty": 9, "feasibility": 6, "impact": 10, "exclusivity": 5, "competition": 4, "extensibility": 10, "funding": 8, "risk_adj": "75", "gap": "crossover_gap", "why": "AI全栈能力 + 科学场景"},
        {"name": "碳点焦亡机制", "novelty": 6, "feasibility": 5, "impact": 8, "exclusivity": 8, "competition": 7, "extensibility": 5, "funding": 6, "risk_adj": "65", "gap": "perspective_gap", "why": "曲老师合作 + 初步数据"},
    ]

    st.markdown("### 多维度评分矩阵")

    score_data = []
    for n in sorted(niches_data, key=lambda x: x["risk_adj"], reverse=True):
        score_data.append({
            "Niche": n["name"],
            "新颖性": n["novelty"],
            "可行性": n["feasibility"],
            "影响力": n["impact"],
            "独占性": n["exclusivity"],
            "竞争度": n["competition"],
            "延伸性": n["extensibility"],
            "基金": n["funding"],
            "风险调整分": n["risk_adj"],
        })
    st.dataframe(score_data, use_container_width=True, hide_index=True)

    st.markdown("---")
    st.subheader("🏆 推荐 Niche: 膜-肽MD加速框架")

    col_a, col_b = st.columns(2)

    with col_a:
        st.markdown("**为什么是你**")
        st.markdown("- ✅ MD + ML dual expertise (rare combination)")
        st.markdown("- ✅ Theory collaborator + physics-constrained framework")
        st.markdown("- ✅ Unique dataset (pre-generated MD trajectories)")
        st.markdown("- ✅ Low competition (computational MD + ML intersection)")
        st.markdown("- ✅ Clear publication path")

    with col_b:
        st.markdown("**风险压力测试**")
        st.error("最坏: 方法不收敛 → 至少可发技术报告 (JCTC)")
        st.warning("中等: 部分加速 → JCP/JCTC")
        st.success("最好: 通用框架 → Nature Comp Sci / JACS")

    st.markdown("---")
    st.subheader("备份 Niche")
    st.info(
        "**CD Foundation Model** — 如果MD加速框架遇到blocker，切换到CD FM。"
        "风险：Sakana/DeepMind可能做通用科学FM。差异化：垂直CD领域的深度。"
    )


# ── Phase 5: Roadmap ───────────────────────────────────
elif "🛤️ 路线图" in phase:
    st.title("🛤️ Phase 5: 战略路线图")
    st.markdown('*「怎么走，什么时候进/退」*')

    st.subheader("📅 3个月行动计划")

    milestones = [
        ("Week 1-2", "文献深挖：膜-肽MD加速的最新方法", "🔵 进行中"),
        ("Week 3-4", "Tokenizer模块完善 + 物理损失验证", "⚪ 待开始"),
        ("Week 5-6", "LAM模块实现 + predictiveness验证", "⚪ 待开始"),
        ("Week 7-8", "Dynamics + PolicyNet联调", "⚪ 待开始"),
        ("Week 9-10", "端到端测试 + 基准对比", "⚪ 待开始"),
        ("Week 11-12", "Draft manuscript + collaborator review", "⚪ 待开始"),
        ("Week 13", "🏆 投稿 JCTC/JCP", "⚪ 待开始"),
    ]

    for week, desc, status in milestones:
        cols = st.columns([2, 6, 2])
        with cols[0]:
            st.markdown(f"**{week}**")
        with cols[1]:
            st.markdown(desc)
        with cols[2]:
            st.markdown(status)

    st.markdown("---")
    st.subheader("🚦 关键决策点")

    decisions = [
        ("Week 4", "Tokenizer物理损失有效？", "继续 → LAM", "重新设计 → 损失函数review"),
        ("Week 8", "LAM predictiveness > baseline？", "继续 → 联调", "简化架构 → 减模块"),
        ("Week 12", "端到端性能优于baseline？", "投稿 JCTC", "投稿 lower tier 或 补实验"),
        ("任何时候", "竞争者发表相关工作？", "评估差异化 → 加速", "如果被preempt → 切换到CD FM"),
    ]

    for when, condition, action_a, action_b in decisions:
        st.markdown(f"**{when}** | 如果 {condition}")
        c1, c2 = st.columns(2)
        with c1:
            st.success(f"→ {action_a}")
        with c2:
            st.error(f"→ {action_b}")

    st.markdown("---")
    st.subheader("⚠️ 风险与预案")

    risk_cols = st.columns(3)
    with risk_cols[0]:
        st.error("方法不收敛 (30%)")
        st.caption("预案: 简化架构 → 两阶段发 → 先发tokenizer")
    with risk_cols[1]:
        st.warning("竞争者抢先 (20%)")
        st.caption("预案: 监控arXiv → 差异化 → 必要时切换到CD FM")
    with risk_cols[2]:
        st.warning("合作延迟 (25%)")
        st.caption("预案: Async collaborator review → push forward independently")

    st.markdown("---")
    st.info("🔄 **下次战略 Review**: 2026年7月15日，或竞争者发表相关工作时立即触发。")


# ── Full Report ────────────────────────────────────────
elif "📊 完整报告" in phase:
    st.title("📊 Academic CSO 完整战略报告")
    st.caption("对标 Sakana AI Marlin — Virtual CSO for Academic Research")
    st.caption("分析日期: 2026-06-16")

    # Use the CSOReport markdown renderer
    st.markdown("---")

    st.markdown("## 📋 研究者画像")
    st.markdown("**Researcher** | phd_mid | University / Research Institute")
    st.markdown("- 学术身份: AI + Domain Science + Multi-Agent Systems")
    st.markdown("- 核心技能: AI Agent Architecture (9/10), MD simulation (8/10), ML/PyTorch (8/10)")
    st.markdown("- 长期目标: Postdoc / Industry / Startup")
    st.markdown("- 约束: 2 top-journal papers | computational focus | dual-site")

    st.markdown("---")
    st.markdown("## 🗺️ 领域格局: AI4S + CD + Agent")
    st.markdown("""
    | 子方向 | 状态 | 热度 | 趋势 | 壁垒 |
    |--------|------|------|------|------|
    | Autonomous Research Agents | open | 9.5/10 | 📈 | Agent架构 |
    | CD Foundation Model | open | 9.0/10 | 📈 | GPU + 10K论文 |
    | Self-improving Agents | open | 8.5/10 | 📈 | Agent工程 |
    | 膜-肽MD加速 | open | 7.5/10 | 📈 | MD+ML双重 |
    | 碳点焦亡 | partial | 6.0/10 | 📊 | 湿实验 |
    """)

    st.markdown("---")
    st.markdown("## 🏇 竞争态势")
    st.markdown("""
    | 研究组 | 方向 | 风险 | 盲区 |
    |--------|------|------|------|
    | Sakana AI | Autonomous Agents | 🔴 | 学术niche深度 |
    | Google DeepMind | AI4S FM | 🔴 | CD领域知识 |
    | 上海交大 | 碳点光动力 | 🟡 | 计算建模 |
    | Stanford | Self-improving | 🟡 | 科研场景落地 |
    """)

    st.markdown("---")
    st.markdown("## 🎯 Niche 排名")

    st.markdown("""
    | # | Niche | 新颖 | 可行 | 影响 | 独占 | 竞争 | 风险调整 |
    |---|-------|------|------|------|------|------|---------|
    | 1 | 膜-肽MD加速框架 | 9 | 8 | 7 | 9 | 8 | **85** |
    | 2 | CD Foundation Model | 8 | 7 | 9 | 7 | 6 | **80** |
    | 3 | Autonomous Research Agent (学术版) | 8 | 8 | 9 | 6 | 5 | **78** |
    | 4 | Self-improving Agent for Science | 9 | 6 | 10 | 5 | 4 | **75** |
    | 5 | 碳点焦亡机制 | 6 | 5 | 8 | 8 | 7 | **65** |
    """)

    st.markdown("---")
    st.markdown("## 🥇 推荐: Cross-Scale MD Acceleration Framework")

    st.markdown("**Why you**: MD + ML dual expertise (rare) | physics-constrained framework | unique data | low competition")
    st.markdown("**Risk**: Worst → technical report | Mid → field journal | Best → high-impact")
    st.markdown("**Backup**: Foundation Model direction — switch if acceleration hits a blocker")

    st.success("🎯 Core insight: Don't chase the hottest field. Your unique intersection is your moat.")

    st.download_button(
        "📥 下载完整报告 (Markdown)",
        data="# Academic CSO 战略报告\n\n...",
        file_name="academic-cso-report-2026-06-16.md",
        mime="text/markdown",
    )


# ── Footer ─────────────────────────────────────────────
st.markdown("---")
st.caption("策士 v1.0.0 · Academic CSO · 对标 Sakana AI Marlin · MIT License")
st.caption("选题之前，先选战场。")
