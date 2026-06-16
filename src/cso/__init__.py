"""Academic CSO (策士) — 学术策略官

对标 Sakana AI Marlin 的学术版 Virtual CSO。
L4 战略层：选题之前，先选战场。
"""

from cso.models import (
    CareerStage,
    RiskLevel,
    TrendDirection,
    VerificationStatus,
    ResearcherProfile,
    SkillItem,
    Publication,
    Resource,
    LandscapeMap,
    Subfield,
    Competitor,
    CompetitiveLandscape,
    NicheScore,
    RiskScenario,
    CandidateNiche,
    NicheRanking,
    StrategicRoadmap,
    Milestone,
    DecisionPoint,
    ResourceNeed,
    ContingencyPlan,
    CSOReport,
)

from cso.profile import build_profile, ResearcherProfileBuilder
from cso.landscape import LandscapeMapper
from cso.competitor import CompetitiveIntelligence
from cso.niche import NicheAnalyzer
from cso.roadmap import RoadmapBuilder

__version__ = "1.0.0"
__all__ = [
    # Models
    "CareerStage", "RiskLevel", "TrendDirection", "VerificationStatus",
    "ResearcherProfile", "SkillItem", "Publication", "Resource",
    "LandscapeMap", "Subfield",
    "Competitor", "CompetitiveLandscape",
    "NicheScore", "RiskScenario", "CandidateNiche", "NicheRanking",
    "StrategicRoadmap", "Milestone", "DecisionPoint", "ResourceNeed", "ContingencyPlan",
    "CSOReport",
    # Analyzers
    "build_profile", "ResearcherProfileBuilder",
    "LandscapeMapper", "CompetitiveIntelligence",
    "NicheAnalyzer", "RoadmapBuilder",
]
