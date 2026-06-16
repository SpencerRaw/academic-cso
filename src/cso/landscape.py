"""Phase 2: Landscape Mapping.

"领域格局什么样" — 对标 Marlin 的长时间自主检索。
广度优先扫描 + 深度优先钻探 + 动态剪枝。
"""

from cso.models import (
    LandscapeMap, Subfield, TrendDirection, VerificationStatus,
)


class LandscapeMapper:
    """Map a research domain: subfields, trends, barriers, methods."""

    @staticmethod
    def score_trend(paper_counts: list[int], years: list[int]) -> tuple[TrendDirection, float]:
        """Score trend direction and magnitude from yearly paper counts.

        Args:
            paper_counts: [count_2023, count_2024, count_2025]
            years: [2023, 2024, 2025]

        Returns:
            (TrendDirection, annual_growth_rate_pct)
        """
        if len(paper_counts) < 2:
            return TrendDirection.STABLE, 0.0

        # Simple linear regression slope as growth rate
        n = len(paper_counts)
        x_mean = sum(years) / n
        y_mean = sum(paper_counts) / n

        if y_mean == 0:
            return TrendDirection.STABLE, 0.0

        numerator = sum((years[i] - x_mean) * (paper_counts[i] - y_mean) for i in range(n))
        denominator = sum((years[i] - x_mean) ** 2 for i in range(n))

        if denominator == 0:
            return TrendDirection.STABLE, 0.0

        slope = numerator / denominator
        growth_rate = (slope / y_mean) * 100 if y_mean > 0 else 0

        if growth_rate > 10:
            return TrendDirection.RISING, round(growth_rate, 1)
        elif growth_rate < -10:
            return TrendDirection.DECLINING, round(growth_rate, 1)
        else:
            return TrendDirection.STABLE, round(growth_rate, 1)

    @staticmethod
    def estimate_entry_barrier(subfield: Subfield, resources: list[str]) -> str:
        """Estimate entry barrier based on needed resources vs available ones.

        In production, this would be informed by web_search results about
        typical equipment/methods used in the subfield.

        For now, returns a descriptive string that the agent fills in.
        """
        required_keywords = {
            "cryo-EM": "cryo-EM",
            "synchrotron": "synchrotron",
            "NMR": "NMR spectrometer",
            "GPU": "GPU cluster",
            "HPC": "HPC cluster",
            "patient": "patient samples",
            "animal": "animal facility",
            "cleanroom": "cleanroom",
            "mass_spec": "mass spectrometry",
        }

        barriers = []
        available_lower = [r.lower() for r in resources]

        for keyword, resource_name in required_keywords.items():
            if keyword.lower() in subfield.name.lower() or keyword.lower() in " ".join(subfield.key_questions).lower():
                if not any(keyword.lower() in a for a in available_lower):
                    barriers.append(resource_name)

        if not barriers:
            return "standard lab equipment — low barrier"
        return f"requires: {', '.join(barriers)}"

    @staticmethod
    def compute_hotness(
        subfield: Subfield,
        paper_growth: float,
        top_venue_presence: bool,
        funding_availability: str,
    ) -> float:
        """Compute a 0-10 hotness score for a subfield.

        Components:
        - Paper growth rate (0-4 pts): >20%/yr = 4, 10-20% = 3, 0-10% = 2, <0% = 1
        - Top venue presence (0-3 pts): yes = 3, no = 0
        - Funding availability (0-3 pts): abundant = 3, moderate = 2, limited = 1, none = 0
        """
        score = 0.0

        # Growth component
        if paper_growth > 20:
            score += 4
        elif paper_growth > 10:
            score += 3
        elif paper_growth > 0:
            score += 2
        elif paper_growth > -10:
            score += 1

        # Venue component
        if top_venue_presence:
            score += 3

        # Funding component
        funding_map = {"abundant": 3, "moderate": 2, "limited": 1, "none": 0, "": 1}
        score += funding_map.get(funding_availability.lower(), 1)

        return min(score, 10.0)

    @staticmethod
    def identify_blanks(
        landscape: LandscapeMap,
        profile_domains: list[str],
        profile_skills: list[str],
    ) -> list[dict]:
        """Identify research gaps and blanks in the landscape.

        Returns list of dicts with:
        - type: method_gap / data_gap / perspective_gap / crossover_gap
        - description
        - subfield
        - confidence: high / medium / low
        """
        blanks = []

        for sf in landscape.subfields:
            # Method gap: subfield doesn't use a method the researcher knows
            for skill in profile_skills:
                if skill.lower() not in " ".join(sf.key_questions).lower():
                    blanks.append({
                        "type": "method_gap",
                        "description": f"Apply {skill} to {sf.name}",
                        "subfield": sf.name,
                        "confidence": "medium",
                    })

            # Crossover gap: two subfields that haven't been connected
            for sf2 in landscape.subfields:
                if sf2.name != sf.name:
                    blanks.append({
                        "type": "crossover_gap",
                        "description": f"Connect {sf.name} × {sf2.name}",
                        "subfield": f"{sf.name} × {sf2.name}",
                        "confidence": "low",
                    })

        return blanks

    @staticmethod
    def summarize(landscape: LandscapeMap) -> str:
        """One-paragraph landscape summary."""
        rising = [sf.name for sf in landscape.subfields if sf.paper_count_trend == TrendDirection.RISING]
        declining = [sf.name for sf in landscape.subfields if sf.paper_count_trend == TrendDirection.DECLINING]

        parts = [f"Domain '{landscape.domain}' has {len(landscape.subfields)} subfields."]
        if rising:
            parts.append(f"Rising: {', '.join(rising)}.")
        if declining:
            parts.append(f"Declining: {', '.join(declining)}.")

        high_barrier = [sf.name for sf in landscape.subfields if "requires:" in sf.entry_barrier]
        if high_barrier:
            parts.append(f"High entry barrier: {', '.join(high_barrier)}.")

        return " ".join(parts)
