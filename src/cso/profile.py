"""Phase 1: Researcher Profile Construction.

"我是谁，我能做什么" — 构建研究者的完整战略画像。
"""

from cso.models import (
    CareerStage, ResearcherProfile, SkillItem, Publication, Resource,
)


def build_profile(
    name: str,
    career_stage: CareerStage,
    institution: str,
    lab: str = "",
    technical_skills: list[dict] | None = None,
    domain_knowledge: list[str] | None = None,
    resources: list[dict] | None = None,
    collaborators: list[str] | None = None,
    publications: list[dict] | None = None,
    in_review: list[str] | None = None,
    academic_identity: str = "",
    graduation_requirements: str = "",
    advisor_preferences: str = "",
    funding_status: str = "",
    available_hours_per_week: int = 40,
    post_phd_goal: str = "",
    desired_identity: str = "",
) -> ResearcherProfile:
    """Build a ResearcherProfile from structured input.

    Args:
        name: Researcher name
        career_stage: PhD early/mid/late, postdoc, PI
        institution: University or institute
        lab: Lab/group name
        technical_skills: [{"name": "MD simulation", "proficiency": 8, "years": 3}, ...]
        domain_knowledge: ["carbon dots", "immunogenic cell death", ...]
        resources: [{"name": "GPU cluster", "type": "equipment", "exclusivity": "shared"}, ...]
        collaborators: ["Prof. X (cryo-EM)", ...]
        publications: [{"title": "...", "journal": "JACS", "year": 2025, "citations": 12}, ...]
        in_review: ["Manuscript at Nature Comm", ...]
        academic_identity: "那个做碳点焦亡的人"
        graduation_requirements: "2篇一作顶刊"
        advisor_preferences: "偏计算，不碰湿实验"
        funding_status: "abundant" / "tight" / "none"
        available_hours_per_week: How many hours for new projects
        post_phd_goal: "postdoc" / "industry" / "startup"
        desired_identity: How they want to be remembered

    Returns:
        ResearcherProfile with all fields populated
    """
    skills = [SkillItem(**s) for s in (technical_skills or [])]
    pubs = [Publication(**p) for p in (publications or [])]
    res = [Resource(**r) for r in (resources or [])]

    return ResearcherProfile(
        name=name,
        career_stage=career_stage,
        institution=institution,
        lab=lab,
        technical_skills=skills,
        domain_knowledge=domain_knowledge or [],
        resources=res,
        collaborators=collaborators or [],
        publications=pubs,
        in_review=in_review or [],
        academic_identity=academic_identity,
        graduation_requirements=graduation_requirements,
        advisor_preferences=advisor_preferences,
        funding_status=funding_status,
        available_hours_per_week=available_hours_per_week,
        post_phd_goal=post_phd_goal,
        desired_identity=desired_identity,
    )


class ResearcherProfileBuilder:
    """Interactive profile builder with validation and gap detection."""

    @staticmethod
    def assess_strengths(profile: ResearcherProfile) -> dict:
        """Identify top strengths from profile."""
        strengths = {}

        # Technical depth
        top_skills = sorted(profile.technical_skills, key=lambda s: s.proficiency, reverse=True)
        if top_skills:
            strengths["top_skill"] = f"{top_skills[0].name} (proficiency {top_skills[0].proficiency}/10)"

        # Publication track record
        first_author_pubs = [p for p in profile.publications if p.is_first_author]
        if first_author_pubs:
            best = max(first_author_pubs, key=lambda p: p.citations or 0)
            strengths["best_pub"] = f"{best.journal} ({best.year}, {best.citations} citations)"

        # Resource exclusivity
        exclusive = [r for r in profile.resources if r.exclusivity == "exclusive"]
        if exclusive:
            strengths["exclusive_resources"] = [r.name for r in exclusive]

        # Breadth
        if len(profile.domain_knowledge) >= 3:
            strengths["domain_breadth"] = f"Covers {len(profile.domain_knowledge)} domains"

        return strengths

    @staticmethod
    def detect_gaps(profile: ResearcherProfile) -> list[str]:
        """Flag missing or weak areas in the profile."""
        gaps = []

        if not profile.academic_identity:
            gaps.append("No academic identity defined — '那个做XX的人' is empty")

        if not profile.post_phd_goal:
            gaps.append("Post-PhD goal not defined — strategic direction unclear")

        if not profile.domain_knowledge:
            gaps.append("No domain knowledge areas listed")

        if not profile.technical_skills:
            gaps.append("No technical skills listed")

        if profile.funding_status in ("tight", "none", ""):
            gaps.append(f"Funding is {profile.funding_status or 'unknown'} — may constrain options")

        high_skills = [s for s in profile.technical_skills if s.proficiency >= 8]
        if len(high_skills) < 2:
            gaps.append("Fewer than 2 high-proficiency (≥8) skills — niche options limited")

        return gaps

    @staticmethod
    def capability_summary(profile: ResearcherProfile) -> str:
        """One-paragraph capability summary."""
        top = [s.name for s in sorted(profile.technical_skills, key=lambda s: s.proficiency, reverse=True)[:3]]
        domains = profile.domain_knowledge[:3]
        pub_count = len(profile.publications)
        first_author = len([p for p in profile.publications if p.is_first_author])

        return (
            f"{profile.name} is a {profile.career_stage.value} at {profile.institution}, "
            f"specializing in {', '.join(domains) if domains else 'TBD'}. "
            f"Core technical skills: {', '.join(top) if top else 'TBD'}. "
            f"Publication record: {pub_count} papers ({first_author} first-author). "
            f"Resources: {len(profile.resources)} items, {len(profile.collaborators)} collaborators. "
            f"Goal: {profile.post_phd_goal or 'TBD'}."
        )
