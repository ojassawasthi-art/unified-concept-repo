"""Stateless review loop. The MCP client carries its own brief and review notes."""
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class Contribution(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    finding: str = Field(min_length=1)
    reason: str = Field(min_length=1)
    basis: Literal["brief", "source", "assumption", "judgment"]
    evidence: str = Field(min_length=1, description="Brief detail, source locator, or explicit assumption or judgment.")
    builds_on: list[str] = Field(default_factory=list, description="Earlier-stage role IDs reviewed.")


STAGES = [
    ("Understand the brief", ["account-manager", "general-researcher", "customer-insights-researcher", "content-researcher"]),
    ("Study the market", ["competitive-analysis-researcher", "trends-researcher", "media-researcher", "memes-researcher", "algorithms-researcher"]),
    ("Set direction", ["brand-strategist", "creative-director", "content-manager", "creative-project-manager", "hr-operations-expert"]),
    ("Develop the message", ["hook-creator", "copywriter", "content-writer", "scriptwriter", "seo-writer"]),
    ("Plan production", ["graphic-designer", "content-producer", "video-editor", "web-developer", "seo-specialist"]),
    ("Reach the audience", ["social-media-manager", "pr-and-media-relations-specialist", "influencer-and-partnerships-manager", "lead-hunter", "sales-closer"]),
    ("Measure and review", ["performance-marketer", "email-and-crm-manager", "marketing-analyst", "conversion-rate-optimization-specialist", "editor-and-fact-checker"]),
]


def advance(brief, notes, catalog):
    if not brief.strip():
        raise ValueError("Supply the user's brief.")
    sequence = [role for _, roles in STAGES for role in roles]
    if len(sequence) != len(set(sequence)) or set(sequence) != set(catalog):
        raise RuntimeError("Workflow and catalog differ.")
    if set(notes) - set(sequence):
        raise ValueError("Use only role IDs listed by run_team.")
    earlier = set()
    rows = []
    for title, roles in STAGES:
        pending = []
        for role in roles:
            note = notes.get(role)
            if isinstance(note, str) or note is None:
                pending.append(role)
                continue
            if earlier and not note.builds_on:
                raise ValueError(f"{role} must identify an earlier contribution it reviewed.")
            if set(note.builds_on) - earlier:
                raise ValueError(f"{role} may reference only completed roles from earlier stages.")
            rows.append({"stage": title, "role_id": role, "role": catalog[role]["name"],
                         **note.model_dump()})
        if pending:
            later = sequence[sequence.index(roles[-1]) + 1:]
            if any(isinstance(notes.get(role), Contribution) for role in later):
                raise ValueError("Finish the current stage before submitting later-stage reviews.")
            return {
                "status": "reviewing", "reviewed": len(rows), "stage": title, "brief": brief,
                "roles": [catalog[r] for r in pending],
                "prior_findings": [r for r in rows if r["role_id"] in earlier],
                "legacy_notes_to_expand": {r: notes[r] for r in pending if isinstance(notes.get(r), str)},
                "next": "Act as each assigned specialist. For each role submit finding, reason, basis "
                        "(brief/source/assumption/judgment), evidence, and builds_on. Use actual source "
                        "locators for sourced claims. For a hypothesis, state what would test it. "
                        "After stage one, cite at least one earlier role ID in builds_on and explain "
                        "in reason how its finding changes, supports or conflicts with yours. If a role "
                        "has little bearing, give a scoped finding and explain why. For legacy text, "
                        "expand it without inventing evidence. Keep notes concise. Call run_team "
                        "again with the same brief and all accumulated notes until ready_to_synthesize."
            }
        earlier.update(roles)
    return {"status": "ready_to_synthesize", "reviewed": len(rows), "brief": brief,
            "contributions": {r["role_id"]: notes[r["role_id"]].model_dump() for r in rows},
            "report_rows": rows,
            "next": "Deliver one response in the user's language. Lead with the requested artifact and "
                    "the decisions behind it. Show consequential disagreements, the roles involved, "
                    "which option you chose and why, or the evidence needed to resolve them. Then "
                    "include a compact role-by-role findings table covering EVERY report_rows entry "
                    "once, with role, finding, reason and evidence or assumption. Preserve source "
                    "locators. Distinguish proposals from actions actually executed. Never claim "
                    "independent human or agent verification. Do not present 34 separate reports."}
