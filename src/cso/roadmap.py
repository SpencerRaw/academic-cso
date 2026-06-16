"""Phase 5: Strategic Roadmap.

"怎么走，什么时候进/退" — 路线图 + 决策点 + 风险预案。
"""

import datetime
from cso.models import (
    CandidateNiche, StrategicRoadmap, Milestone, DecisionPoint,
    ResourceNeed, ContingencyPlan,
)


class RoadmapBuilder:
    """Build a strategic roadmap from a ranked niche analysis."""

    @staticmethod
    def build(
        recommended: CandidateNiche,
        backup: CandidateNiche | None = None,
        short_term_milestones: list[dict] | None = None,
        mid_term_milestones: list[dict] | None = None,
        long_term_vision: str = "",
        key_decisions: list[dict] | None = None,
        resource_needs: list[dict] | None = None,
        contingencies: list[dict] | None = None,
        backup_trigger: str = "",
        next_review: str = "",
    ) -> StrategicRoadmap:
        """Build a complete strategic roadmap.

        Args:
            recommended: Top-ranked niche
            backup: Backup niche (usually #2 or #3)
            short_term_milestones: [{"description": "...", "deadline": "Week 4", "depends_on": []}, ...]
            mid_term_milestones: Same structure
            long_term_vision: Free text describing 3-year vision
            key_decisions: [{"when": "...", "condition": "...", "action_a": "...", "action_b": "..."}, ...]
            resource_needs: [{"item": "...", "status": "have/need_buy/...", "estimated_cost": "...", "notes": "..."}, ...]
            contingencies: [{"risk": "...", "probability_pct": 30, "plan": "..."}, ...]
            backup_trigger: "When to switch to backup niche"
            next_review: "2026-07-15" or "in 1 month"

        Returns:
            StrategicRoadmap
        """
        short = [Milestone(**m) for m in (short_term_milestones or [])]
        mid = [Milestone(**m) for m in (mid_term_milestones or [])]
        decisions = [DecisionPoint(**d) for d in (key_decisions or [])]
        resources = [ResourceNeed(**r) for r in (resource_needs or [])]
        risks = [ContingencyPlan(**c) for c in (contingencies or [])]

        return StrategicRoadmap(
            recommended_niche=recommended,
            backup_niche=backup,
            short_term=short,
            mid_term=mid,
            long_term=long_term_vision,
            key_decisions=decisions,
            resource_needs=resources,
            contingencies=risks,
            backup_trigger=backup_trigger,
            next_review_date=next_review,
        )

    @staticmethod
    def default_milestones(niche_name: str, start_week: int = 1) -> list[dict]:
        """Generate default short-term milestones for a niche.

        This is a template — customize based on the specific niche and researcher.
        """
        return [
            {
                "description": f"Literature deep-dive on {niche_name} — verify gap and competition",
                "deadline": f"Week {start_week}",
                "depends_on": [],
            },
            {
                "description": "Define minimum viable experiment (MVE) — what's the smallest experiment that proves the concept?",
                "deadline": f"Week {start_week + 1}",
                "depends_on": [f"Lit review on {niche_name}"],
            },
            {
                "description": "Run MVE and evaluate results",
                "deadline": f"Week {start_week + 4}",
                "depends_on": ["MVE defined"],
            },
            {
                "description": f"Decision point: continue with {niche_name} or switch to backup?",
                "deadline": f"Week {start_week + 5}",
                "depends_on": ["MVE results"],
            },
        ]

    @staticmethod
    def default_decisions(niche_name: str) -> list[dict]:
        """Generate default decision points for a niche."""
        return [
            {
                "when": "After initial lit review (~Week 1)",
                "condition": "Gap confirmed AND no imminent scoop risk",
                "action_a": f"Proceed with {niche_name}",
                "action_b": "Re-evaluate: is the gap real? Switch to backup?",
            },
            {
                "when": "After MVE results (~Week 5)",
                "condition": "Results are promising (effect observed or null result is informative)",
                "action_a": "Scale up to full experiment",
                "action_b": "If no signal at all → switch to backup niche",
            },
            {
                "when": "If competitor publishes on this niche",
                "condition": "Preprint or publication appears from competitor",
                "action_a": "Assess: does their result preempt ours? If yes → switch",
                "action_b": "If no (different angle) → continue but accelerate timeline",
            },
        ]

    @staticmethod
    def estimate_resources(niche_name: str, profile_resources: list[str]) -> list[dict]:
        """Estimate resource needs based on niche and existing resources."""
        resources = []

        # Computational niche
        if any(kw in niche_name.lower() for kw in ["md", "simulation", "ml", "model", "neural"]):
            if not any("GPU" in r or "gpu" in r for r in profile_resources):
                resources.append({
                    "item": "GPU compute",
                    "status": "need_access",
                    "estimated_cost": "¥3,000-10,000/month (cloud)",
                    "notes": "Check if university cluster available first",
                })

        # Experimental niche
        if any(kw in niche_name.lower() for kw in ["synthesis", "characterization", "experiment", "wet"]):
            resources.append({
                "item": "Lab access for synthesis/characterization",
                "status": "need_collaborate",
                "estimated_cost": "Variable — depends on collaborator",
                "notes": "Identify wet-lab collaborator early",
            })

        # Always need
        resources.append({
            "item": "Literature monitoring",
            "status": "have",
            "estimated_cost": "¥0 (Hermes cron job)",
            "notes": "Set up arXiv/bioRxiv alert cron for this niche",
        })

        return resources

    @staticmethod
    def evaluate_timeline_risk(
        milestones: list[Milestone],
        competitor_speed: str,  # "very_high" / "high" / "moderate" / "low"
    ) -> str:
        """Evaluate timeline risk: can you finish before competitors publish?"""
        total_weeks = 0
        for m in milestones:
            if "Week" in m.deadline:
                try:
                    total_weeks = max(total_weeks, int(m.deadline.split()[-1]))
                except ValueError:
                    pass

        speed_map = {
            "very_high": "Competitors publish very fast — you need results in <8 weeks",
            "high": "Competitors are active — aim for results in <12 weeks",
            "moderate": "Reasonable window — 12-20 weeks should be safe",
            "low": "Low time pressure — you have 20+ weeks",
        }

        return speed_map.get(competitor_speed, speed_map["moderate"])
