"""Core data models for Academic CSO (策士).

Phase 1: Researcher Profile
Phase 2: Landscape Map
Phase 3: Competitor Intelligence
Phase 4: Niche Identification & Ranking
Phase 5: Strategic Roadmap
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional
import datetime


# ── Enums ──────────────────────────────────────────────

class CareerStage(str, Enum):
    PHD_EARLY = "phd_early"
    PHD_MID = "phd_mid"
    PHD_LATE = "phd_late"
    POSTDOC = "postdoc"
    PI_JUNIOR = "pi_junior"
    PI_SENIOR = "pi_senior"

class RiskLevel(str, Enum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"

class TrendDirection(str, Enum):
    RISING = "rising"
    STABLE = "stable"
    DECLINING = "declining"

class VerificationStatus(str, Enum):
    VERIFIED = "verified"        # DOI-backed
    INFERRED = "inferred"        # Logical chain, no direct paper
    UNSUPPORTED = "unsupported"  # No literature found


# ── Phase 1: Researcher Profile ────────────────────────

@dataclass
class SkillItem:
    """A specific technical skill with proficiency."""
    name: str
    proficiency: int  # 1-10
    years: float = 0
    notes: str = ""


@dataclass
class Publication:
    title: str
    journal: str
    year: int
    citations: int = 0
    is_first_author: bool = False


@dataclass
class Resource:
    name: str
    resource_type: str  # equipment, data, software, collaboration
    exclusivity: str    # exclusive, shared, need_access
    notes: str = ""


@dataclass
class ResearcherProfile:
    """Phase 1 output: complete strategic profile of a researcher."""
    name: str
    career_stage: CareerStage
    institution: str
    lab: str = ""

    # Capability assets
    technical_skills: list[SkillItem] = field(default_factory=list)
    domain_knowledge: list[str] = field(default_factory=list)
    resources: list[Resource] = field(default_factory=list)
    collaborators: list[str] = field(default_factory=list)

    # Publication assets
    publications: list[Publication] = field(default_factory=list)
    in_review: list[str] = field(default_factory=list)
    academic_identity: str = ""  # "那个做XX的人"

    # Constraints
    graduation_requirements: str = ""
    advisor_preferences: str = ""
    funding_status: str = ""      # abundant / tight / none
    available_hours_per_week: int = 40

    # Long-term goals
    post_phd_goal: str = ""      # postdoc / industry / startup
    desired_identity: str = ""   # how they want to be remembered

    # Meta
    created_at: str = field(default_factory=lambda: datetime.datetime.now().isoformat())


# ── Phase 2: Landscape Map ─────────────────────────────

@dataclass
class Subfield:
    """A sub-direction within a research domain."""
    name: str
    key_questions: list[str] = field(default_factory=list)
    state: str = ""  # open / partially_solved / saturated
    paper_count_trend: TrendDirection = TrendDirection.STABLE
    top_venue_presence: bool = False
    funding_availability: str = ""
    entry_barrier: str = ""  # equipment / data / theory
    verification_status: VerificationStatus = VerificationStatus.INFERRED
    verification_refs: list[str] = field(default_factory=list)  # DOIs


@dataclass
class LandscapeMap:
    """Phase 2 output: complete landscape analysis."""
    domain: str
    subfields: list[Subfield] = field(default_factory=list)
    method_spectrum: list[str] = field(default_factory=list)
    hotness_by_subfield: dict[str, float] = field(default_factory=dict)  # subfield_name → 0-10
    total_papers_searched: int = 0
    created_at: str = field(default_factory=lambda: datetime.datetime.now().isoformat())


# ── Phase 3: Competitor Intelligence ───────────────────

@dataclass
class Competitor:
    """A competing research group."""
    name: str
    pi: str
    institution: str
    subfield: str

    # Recent activity
    recent_publications: list[str] = field(default_factory=list)  # titles + journals
    recent_preprints: list[str] = field(default_factory=list)     # arXiv titles
    in_preparation: list[str] = field(default_factory=list)       # lab website hints

    # Capability profile
    technical_approach: str = ""
    data_equipment_advantage: str = ""
    blind_spots: list[str] = field(default_factory=list)
    publication_speed: str = ""  # papers/year estimate
    collaboration_network: list[str] = field(default_factory=list)

    # Risk
    scoop_risk: RiskLevel = RiskLevel.LOW
    scoop_rationale: str = ""


@dataclass
class CompetitiveLandscape:
    """Phase 3 output: complete competitive intelligence."""
    domain: str
    competitors: list[Competitor] = field(default_factory=list)
    overall_scoop_risk: RiskLevel = RiskLevel.LOW
    created_at: str = field(default_factory=lambda: datetime.datetime.now().isoformat())


# ── Phase 4: Niche Scoring ─────────────────────────────

@dataclass
class NicheScore:
    """Multi-dimensional score for a candidate niche."""
    novelty: int = 0          # ×3
    feasibility: int = 0      # ×3
    impact: int = 0           # ×2
    exclusivity: int = 0      # ×2 (your unique advantage)
    competition: int = 0      # ×2 (lower is better)
    extensibility: int = 0    # ×1
    funding_potential: int = 0  # ×1

    @property
    def weighted_total(self) -> float:
        return (
            self.novelty * 3 +
            self.feasibility * 3 +
            self.impact * 2 +
            self.exclusivity * 2 +
            self.competition * 2 +
            self.extensibility * 1 +
            self.funding_potential * 1
        )

    @property
    def max_possible(self) -> float:
        return 10 * (3 + 3 + 2 + 2 + 2 + 1 + 1)  # = 140

    @property
    def normalized(self) -> float:
        return round(self.weighted_total / self.max_possible * 100, 1)


@dataclass
class RiskScenario:
    """Risk scenarios for stress-testing a niche."""
    worst_case: str = ""
    worst_case_publishable: str = ""   # what can still be published?
    medium_case: str = ""
    medium_case_venue: str = ""        # what journal level?
    best_case: str = ""
    best_case_ceiling: str = ""        # maximum journal level?


@dataclass
class CandidateNiche:
    """A candidate research niche with full analysis."""
    name: str
    description: str
    subfield: str

    # Scoring
    score: NicheScore = field(default_factory=NicheScore)
    risk_adjusted_score: float = 0.0

    # Gap analysis
    gap_type: str = ""           # method_gap / data_gap / perspective_gap / crossover_gap
    capability_match: str = ""   # full / partial / need_collaboration
    speed_advantage: str = ""    # yes / at_risk / no

    # Risk
    risk_scenarios: Optional[RiskScenario] = None

    # Why-you argument
    why_you: str = ""

    # Long-term alignment
    aligns_with: list[str] = field(default_factory=list)  # graduation / postdoc / startup


@dataclass
class NicheRanking:
    """Phase 4 output: ranked niche list."""
    niches: list[CandidateNiche] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.datetime.now().isoformat())

    @property
    def top_3(self) -> list[CandidateNiche]:
        return sorted(self.niches, key=lambda n: n.risk_adjusted_score, reverse=True)[:3]

    @property
    def backup(self) -> Optional[CandidateNiche]:
        ranked = sorted(self.niches, key=lambda n: n.risk_adjusted_score, reverse=True)
        return ranked[3] if len(ranked) > 3 else None


# ── Phase 5: Strategic Roadmap ─────────────────────────

@dataclass
class Milestone:
    description: str
    deadline: str  # ISO date or "Week N"
    depends_on: list[str] = field(default_factory=list)


@dataclass
class DecisionPoint:
    when: str
    condition: str
    action_a: str
    action_b: str


@dataclass
class ResourceNeed:
    item: str
    status: str  # have / need_buy / need_collaborate / need_apply
    estimated_cost: str = ""
    notes: str = ""


@dataclass
class ContingencyPlan:
    risk: str
    probability_pct: int
    plan: str


@dataclass
class StrategicRoadmap:
    """Phase 5 output: complete strategic roadmap."""
    recommended_niche: CandidateNiche
    backup_niche: Optional[CandidateNiche] = None

    # Timeline
    short_term: list[Milestone] = field(default_factory=list)    # 3 months
    mid_term: list[Milestone] = field(default_factory=list)      # 1 year
    long_term: str = ""                                           # 3 years

    # Decisions
    key_decisions: list[DecisionPoint] = field(default_factory=list)

    # Resources
    resource_needs: list[ResourceNeed] = field(default_factory=list)

    # Risks
    contingencies: list[ContingencyPlan] = field(default_factory=list)
    backup_trigger: str = ""  # when to switch to backup niche

    # Review
    next_review_date: str = ""
    review_triggers: list[str] = field(default_factory=list)

    created_at: str = field(default_factory=lambda: datetime.datetime.now().isoformat())


# ── Final Report ───────────────────────────────────────

@dataclass
class CSOReport:
    """Complete Academic CSO strategic report."""
    profile: ResearcherProfile
    landscape: LandscapeMap
    competitive: CompetitiveLandscape
    ranking: NicheRanking
    roadmap: StrategicRoadmap

    analyst: str = "策士 (Academic CSO)"
    version: str = "1.0.0"
    created_at: str = field(default_factory=lambda: datetime.datetime.now().isoformat())

    def to_markdown(self) -> str:
        """Render full report as markdown."""
        # The report template is defined in the SKILL.md
        # This method provides a programmatic renderer
        sections = []
        sections.append(f"# 🎯 Academic CSO 战略报告\n")
        sections.append(f"> {self.analyst} v{self.version}")
        sections.append(f"> 生成时间: {self.created_at}\n")

        # Profile summary
        p = self.profile
        sections.append(f"## 📋 研究者画像\n")
        sections.append(f"- **{p.name}** | {p.career_stage.value} | {p.institution}")
        sections.append(f"- 学术身份: {p.academic_identity or '待定义'}")
        sections.append(f"- 核心技能: {', '.join(s.name for s in p.technical_skills[:5])}")
        sections.append(f"- 长期目标: {p.post_phd_goal or '待明确'}")

        # Landscape summary
        l = self.landscape
        sections.append(f"\n## 🗺️ 领域格局: {l.domain}")
        sections.append(f"| 子方向 | 状态 | 热度 | 顶刊 | 壁垒 |")
        sections.append(f"|--------|------|------|------|------|")
        for sf in l.subfields:
            sections.append(
                f"| {sf.name} | {sf.state} | {l.hotness_by_subfield.get(sf.name, 0):.1f} | "
                f"{'✅' if sf.top_venue_presence else '❌'} | {sf.entry_barrier} |"
            )

        # Competition summary
        c = self.competitive
        sections.append(f"\n## 🏇 竞争态势")
        sections.append(f"| 研究组 | 方向 | Scoop风险 | 盲区 |")
        sections.append(f"|--------|------|----------|------|")
        for comp in c.competitors[:5]:
            sections.append(
                f"| {comp.name} ({comp.pi}) | {comp.subfield} | "
                f"{'🔴' if comp.scoop_risk == RiskLevel.HIGH else '🟡' if comp.scoop_risk == RiskLevel.MEDIUM else '🟢'} | "
                f"{', '.join(comp.blind_spots[:2])} |"
            )

        # Ranking
        r = self.ranking
        sections.append(f"\n## 🎯 Niche 排名")
        sections.append(f"| # | Niche | 新颖 | 可行 | 影响 | 独占 | 竞争 | 总分 | 风险调整 |")
        sections.append(f"|---|-------|------|------|------|------|------|------|---------|")
        for i, niche in enumerate(r.niches[:5], 1):
            s = niche.score
            sections.append(
                f"| {i} | {niche.name} | {s.novelty} | {s.feasibility} | {s.impact} | "
                f"{s.exclusivity} | {s.competition} | {s.weighted_total:.0f} | {niche.risk_adjusted_score:.0f} |"
            )

        # Roadmap
        rm = self.roadmap
        sections.append(f"\n## 🛤️ 推荐路线: {rm.recommended_niche.name}")
        sections.append(f"\n### 短期 (3个月)")
        for m in rm.short_term:
            sections.append(f"- [{m.deadline}] {m.description}")
        sections.append(f"\n### 中期 (1年)")
        for m in rm.mid_term:
            sections.append(f"- [{m.deadline}] {m.description}")
        sections.append(f"\n### 长期\n{rm.long_term}")

        return "\n".join(sections)
