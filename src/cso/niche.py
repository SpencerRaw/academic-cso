"""Phase 4: Niche Identification & Ranking.

"哪个空白是我能赢的" — 多维度评分 + 风险压力测试 + 排序。
"""

from cso.models import (
    NicheScore, RiskScenario, CandidateNiche, NicheRanking,
    ResearcherProfile, LandscapeMap, CompetitiveLandscape,
    Competitor, RiskLevel,
)


class NicheAnalyzer:
    """Score, rank, and stress-test candidate research niches."""

    # Weight configuration
    WEIGHTS = {
        "novelty": 3,
        "feasibility": 3,
        "impact": 2,
        "exclusivity": 2,
        "competition": 2,
        "extensibility": 1,
        "funding_potential": 1,
    }

    MAX_PER_DIMENSION = 10
    MAX_TOTAL = sum(WEIGHTS.values()) * MAX_PER_DIMENSION  # 140

    @classmethod
    def score_niche(
        cls,
        name: str,
        description: str,
        subfield: str,
        novelty: int,
        feasibility: int,
        impact: int,
        exclusivity: int,
        competition: int,
        extensibility: int = 5,
        funding_potential: int = 5,
        gap_type: str = "",
        capability_match: str = "",
        speed_advantage: str = "",
        why_you: str = "",
        aligns_with: list[str] | None = None,
    ) -> CandidateNiche:
        """Create and score a candidate niche.

        All scores 1-10.
        competition: lower = less competition (10 = no competition, 1 = extremely crowded)
        """
        score = NicheScore(
            novelty=novelty,
            feasibility=feasibility,
            impact=impact,
            exclusivity=exclusivity,
            competition=competition,
            extensibility=extensibility,
            funding_potential=funding_potential,
        )

        return CandidateNiche(
            name=name,
            description=description,
            subfield=subfield,
            score=score,
            risk_adjusted_score=score.weighted_total,  # Will be adjusted later
            gap_type=gap_type,
            capability_match=capability_match,
            speed_advantage=speed_advantage,
            why_you=why_you,
            aligns_with=aligns_with or [],
        )

    @classmethod
    def adjust_for_risk(
        cls,
        niche: CandidateNiche,
        scoop_risk: RiskLevel,
        feasibility_risk: RiskLevel,
    ) -> CandidateNiche:
        """Apply risk discount to a niche's score.

        Risk discount:
        - Low risk: 5% discount
        - Medium risk: 15% discount
        - High risk: 30% discount

        Both scoop and feasibility risks are averaged.
        """
        risk_map = {
            RiskLevel.LOW: 0.05,
            RiskLevel.MEDIUM: 0.15,
            RiskLevel.HIGH: 0.30,
        }

        avg_discount = (risk_map[scoop_risk] + risk_map[feasibility_risk]) / 2
        niche.risk_adjusted_score = niche.score.weighted_total * (1 - avg_discount)
        return niche

    @classmethod
    def stress_test(
        cls,
        niche: CandidateNiche,
        worst_case: str = "",
        worst_publishable: str = "",
        medium_case: str = "",
        medium_venue: str = "",
        best_case: str = "",
        best_ceiling: str = "",
    ) -> CandidateNiche:
        """Add risk scenarios to a niche."""
        niche.risk_scenarios = RiskScenario(
            worst_case=worst_case,
            worst_case_publishable=worst_publishable,
            medium_case=medium_case,
            medium_case_venue=medium_venue,
            best_case=best_case,
            best_case_ceiling=best_ceiling,
        )
        return niche

    @classmethod
    def rank(cls, niches: list[CandidateNiche]) -> NicheRanking:
        """Rank niches by risk-adjusted score (descending)."""
        sorted_niches = sorted(niches, key=lambda n: n.risk_adjusted_score, reverse=True)
        return NicheRanking(niches=sorted_niches)

    @classmethod
    def gap_analysis(
        cls,
        profile: ResearcherProfile,
        landscape: LandscapeMap,
        competitive: CompetitiveLandscape,
    ) -> list[dict]:
        """Systematic gap analysis: cross-reference profile, landscape, and competition.

        Returns list of raw gaps (before scoring). These become candidate niches
        after filtering for capability match.
        """
        gaps = []
        profile_skills = [s.name.lower() for s in profile.technical_skills]
        profile_domains = [d.lower() for d in profile.domain_knowledge]

        # Method gaps: skills researcher has but subfield doesn't use
        for sf in landscape.subfields:
            sf_text = (sf.name + " " + " ".join(sf.key_questions)).lower()
            for skill in profile.technical_skills:
                if skill.name.lower() not in sf_text:
                    gaps.append({
                        "type": "method_gap",
                        "description": f"Apply {skill.name} (proficiency {skill.proficiency}/10) to {sf.name}",
                        "subfield": sf.name,
                        "skill_match": skill.proficiency / 10.0,  # 0-1
                        "competition_pressure": cls._pressure_for(competitive, sf.name),
                    })

        # Crossover gaps: two subfields not yet connected
        for i, sf1 in enumerate(landscape.subfields):
            for sf2 in landscape.subfields[i+1:]:
                gaps.append({
                    "type": "crossover_gap",
                    "description": f"Connect {sf1.name} × {sf2.name}",
                    "subfield": f"{sf1.name} × {sf2.name}",
                    "skill_match": 0.5,  # Crossover is inherently more uncertain
                    "competition_pressure": "low",  # Crossovers typically have less competition
                })

        # Perspective gaps: domain knowledge applied to new subfield
        for sf in landscape.subfields:
            for domain in profile.domains:
                if domain.lower() not in sf.name.lower():
                    gaps.append({
                        "type": "perspective_gap",
                        "description": f"Apply {domain} perspective to {sf.name}",
                        "subfield": sf.name,
                        "skill_match": 0.7,  # Domain knowledge is transferable
                        "competition_pressure": cls._pressure_for(competitive, sf.name),
                    })

        return gaps

    @staticmethod
    def _pressure_for(competitive: CompetitiveLandscape, subfield: str) -> str:
        """Helper: get competition pressure level for a subfield."""
        from cso.competitor import CompetitiveIntelligence
        result = CompetitiveIntelligence.competitive_pressure(competitive, subfield)
        return result["pressure_level"]

    @staticmethod
    def profile_match_score(niche: CandidateNiche, profile: ResearcherProfile) -> float:
        """How well does the researcher's profile match this niche? (0-1)"""
        skills_text = " ".join(s.name.lower() for s in profile.technical_skills)
        domains_text = " ".join(d.lower() for d in profile.domain_knowledge)
        niche_text = (niche.name + " " + niche.description).lower()

        # Count matching skills
        matching_skills = sum(1 for s in profile.technical_skills if s.name.lower() in niche_text)
        skill_score = min(matching_skills / max(len(profile.technical_skills), 1), 1.0)

        # Count matching domains
        matching_domains = sum(1 for d in profile.domain_knowledge if d.lower() in niche_text)
        domain_score = min(matching_domains / max(len(profile.domain_knowledge), 1), 1.0)

        return (skill_score * 0.6 + domain_score * 0.4)
