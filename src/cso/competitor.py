"""Phase 3: Competitive Intelligence.

"谁在做，他们有多快" — 研究组竞争态势分析。
"""

from cso.models import (
    Competitor, CompetitiveLandscape, RiskLevel,
)


class CompetitiveIntelligence:
    """Analyze competing research groups in a domain."""

    @staticmethod
    def assess_scoop_risk(
        competitor: Competitor,
        your_speed: str,  # "fast" / "moderate" / "slow"
    ) -> RiskLevel:
        """Assess scoop risk for a specific competitor.

        Factors:
        - Recent preprints (high signal)
        - "In preparation" on lab website (medium signal)
        - Publication speed (high = more risk)
        - No recent activity (low signal)
        """
        risk_score = 0

        # Preprints are the strongest signal
        if len(competitor.recent_preprints) > 0:
            risk_score += 3 * len(competitor.recent_preprints)

        # "In preparation" hints
        if len(competitor.in_preparation) > 0:
            risk_score += 2 * len(competitor.in_preparation)

        # Publication speed
        speed_map = {"very_high": 4, "high": 3, "moderate": 2, "low": 1, "": 1}
        risk_score += speed_map.get(competitor.publication_speed, 1)

        # Your speed penalty
        your_speed_map = {"fast": 0, "moderate": 2, "slow": 4}
        risk_score += your_speed_map.get(your_speed, 2)

        if risk_score >= 8:
            return RiskLevel.HIGH
        elif risk_score >= 4:
            return RiskLevel.MEDIUM
        else:
            return RiskLevel.LOW

    @staticmethod
    def identify_blind_spots(competitor: Competitor, your_skills: list[str]) -> list[str]:
        """Identify what a competitor likely doesn't cover.

        Compares competitor's approach against your skills.
        Skills you have that they don't mention = their blind spots.
        """
        approach_lower = competitor.technical_approach.lower()
        blind_spots = []

        for skill in your_skills:
            if skill.lower() not in approach_lower:
                blind_spots.append(skill)

        return blind_spots[:5]  # Top 5

    @staticmethod
    def competitive_pressure(
        landscape: CompetitiveLandscape,
        target_subfield: str,
    ) -> dict:
        """Calculate competitive pressure for a specific subfield.

        Returns:
            dict with:
            - pressure_level: "low" / "moderate" / "high" / "extreme"
            - active_groups: count
            - high_risk_groups: count
            - recommendation: "enter" / "enter_cautiously" / "avoid" / "differentiate"
        """
        relevant = [c for c in landscape.competitors if c.subfield == target_subfield]

        if not relevant:
            return {
                "pressure_level": "low",
                "active_groups": 0,
                "high_risk_groups": 0,
                "recommendation": "enter",
            }

        high_risk = [c for c in relevant if c.scoop_risk == RiskLevel.HIGH]
        count = len(relevant)

        if count >= 5 and len(high_risk) >= 2:
            pressure = "extreme"
            rec = "avoid"
        elif count >= 4:
            pressure = "high"
            rec = "differentiate"
        elif count >= 2:
            pressure = "moderate"
            rec = "enter_cautiously"
        else:
            pressure = "low"
            rec = "enter"

        return {
            "pressure_level": pressure,
            "active_groups": count,
            "high_risk_groups": len(high_risk),
            "recommendation": rec,
        }

    @staticmethod
    def summarize(landscape: CompetitiveLandscape) -> str:
        """One-paragraph competitive summary."""
        total = len(landscape.competitors)
        high_risk = len([c for c in landscape.competitors if c.scoop_risk == RiskLevel.HIGH])
        medium_risk = len([c for c in landscape.competitors if c.scoop_risk == RiskLevel.MEDIUM])

        parts = [f"{total} competing groups identified."]
        if high_risk > 0:
            parts.append(f"{high_risk} pose HIGH scoop risk — preprints or imminent publications.")
        if medium_risk > 0:
            parts.append(f"{medium_risk} pose MEDIUM risk.")

        most_active = max(landscape.competitors, key=lambda c: len(c.recent_publications), default=None)
        if most_active:
            parts.append(f"Most active: {most_active.name} ({len(most_active.recent_publications)} recent pubs).")

        return " ".join(parts)
