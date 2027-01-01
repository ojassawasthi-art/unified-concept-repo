#!/usr/bin/env python3
"""
Render web server for UNIFIED-CONCEPT-REPO.
Exposes the unified CLI capabilities over HTTP for Render deployment.
"""

from __future__ import annotations

import asyncio
import json
import os
import sys
from pathlib import Path
from typing import Any, Dict, Optional

# Add project root to path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

try:
    from fastapi import FastAPI, HTTPException
    from fastapi.responses import JSONResponse
    import uvicorn
    FASTAPI_AVAILABLE = True
except ImportError:
    FASTAPI_AVAILABLE = False

# Import our unified components lazily
def _get_persona_loader():
    from roles.persona_loader import PersonaLoader
    loader = PersonaLoader()
    loader.load()
    return loader

def _get_scorer():
    from intelligence.viral_scorer import ViralScorer
    return ViralScorer()

def _get_researcher():
    from intelligence.trend_researcher import TrendResearcher
    return TrendResearcher()

def _get_studio():
    from intelligence.content_studio import ContentStudio, ContentBrief, ContentType
    return ContentStudio()

app = FastAPI(title="Unified-Concept-Repo API", version="1.0.0-beta")

# Lazy singletons
_persona_loader = None
_scorer = None
_researcher = None
_studio = None


def _pl():
    global _persona_loader
    if _persona_loader is None:
        _persona_loader = _get_persona_loader()
    return _persona_loader


def _sc():
    global _scorer
    if _scorer is None:
        _scorer = _get_scorer()
    return _scorer


def _re():
    global _researcher
    if _researcher is None:
        _researcher = _get_researcher()
    return _researcher


def _st():
    global _studio
    if _studio is None:
        _studio = _get_studio()
    return _studio


@app.get("/")
async def root():
    return {
        "name": "UNIFIED-CONCEPT-REPO",
        "version": "1.0.0-beta",
        "status": "running",
        "endpoints": [
            "/roles",
            "/roles/{persona_id}",
            "/intelligence/score",
            "/intelligence/research",
            "/intelligence/create",
            "/features/viral-blog",
            "/features/persona-motion",
            "/features/autonomous-factory",
            "/features/amplify",
        ],
    }


@app.get("/roles")
async def list_roles(domain: Optional[str] = None):
    loader = _pl()
    personas = list(loader._personas.values())
    if domain:
        personas = [p for p in personas if p.domain == domain]
    return {
        "count": len(personas),
        "roles": [
            {
                "id": p.id,
                "name": p.name,
                "domain": p.domain,
                "subdomain": p.subdomain,
                "archetype": p.viralmind_tags.archetype,
                "capabilities": p.capabilities,
            }
            for p in personas
        ],
    }


@app.get("/roles/{persona_id}")
async def get_role(persona_id: str, viral_profile: bool = False):
    loader = _pl()
    persona = loader.get(persona_id)
    if not persona:
        raise HTTPException(status_code=404, detail="Persona not found")
    result = {
        "id": persona.id,
        "name": persona.name,
        "domain": persona.domain,
        "subdomain": persona.subdomain,
        "archetype": persona.viralmind_tags.archetype,
        "capabilities": persona.capabilities,
        "blog_workflows": [w.value for w in persona.blog_workflows],
        "motion_styles": [m.value for m in persona.motion_styles],
        "description": persona.description,
    }
    if viral_profile:
        result["viral_profile"] = loader.get_viral_profile(persona_id)
    return result


@app.post("/intelligence/score")
async def score_content(payload: Dict[str, Any]):
    scorer = _sc()
    content = payload.get("content", "")
    platform = payload.get("platform", "blog")
    if not content:
        raise HTTPException(status_code=400, detail="content is required")
    result = scorer.score(content, platform)
    return result


@app.post("/intelligence/research")
async def research_trends(payload: Dict[str, Any]):
    researcher = _re()
    topic = payload.get("topic", "")
    platform = payload.get("platform", "all")
    timeframe = payload.get("timeframe", "7d")
    if not topic:
        raise HTTPException(status_code=400, detail="topic is required")
    trends = researcher.research(topic, platform, timeframe)
    return {
        "topic": topic,
        "platform": platform,
        "timeframe": timeframe,
        "trends": [
            {
                "topic": t.topic,
                "angle": t.angle,
                "viral_potential": t.viral_potential,
                "confidence": t.confidence,
            }
            for t in trends
        ],
    }


@app.post("/intelligence/create")
async def create_content(payload: Dict[str, Any]):
    studio = _st()
    brief_data = payload.get("brief", {})
    platform = payload.get("platform", "blog")
    brief = ContentBrief(
        topic=brief_data.get("topic", ""),
        platform=platform,
        brand_voice=brief_data.get("brand_voice", ""),
        viral_angles=brief_data.get("viral_angles", []),
        psychological_hooks=brief_data.get("psychological_hooks", []),
    )
    content = studio.create(brief)
    return content.to_dict()


@app.post("/features/viral-blog")
async def viral_blog(payload: Dict[str, Any]):
    topic = payload.get("topic", "")
    platforms = payload.get("platforms", ["blog", "linkedin", "twitter"])
    brand_voice = payload.get("brand_voice", "")
    threshold = payload.get("threshold", 0.75)
    if not topic:
        raise HTTPException(status_code=400, detail="topic is required")
    # Full pipeline via unified engine
    from intelligence.unified_engine import UnifiedEngine
    import asyncio
    engine = asyncio.run(_get_engine())
    result = asyncio.run(
        engine.viral_blog_pipeline(topic, platforms, brand_voice, threshold)
    )
    return result


async def _get_engine():
    from intelligence.unified_engine import UnifiedEngine
    engine = UnifiedEngine()
    await engine.initialize()
    return engine


@app.post("/features/persona-motion")
async def persona_motion(payload: Dict[str, Any]):
    persona_id = payload.get("persona", "")
    topic = payload.get("topic", "")
    motion_type = payload.get("type", "explainer")
    loader = _pl()
    persona = loader.get(persona_id)
    if not persona:
        raise HTTPException(status_code=404, detail="Persona not found")
    return {
        "persona": persona.name,
        "archetype": persona.viralmind_tags.archetype,
        "motion_type": motion_type,
        "topic": topic,
        "motion_styles": [m.value for m in persona.motion_styles],
        "status": "would_generate",
    }


@app.post("/features/autonomous-factory")
async def autonomous_factory(payload: Dict[str, Any]):
    goal = payload.get("goal", "")
    horizon = payload.get("horizon", 30)
    budget = payload.get("budget")
    if not goal:
        raise HTTPException(status_code=400, detail="goal is required")
    from intelligence.unified_engine import UnifiedEngine
    engine = await _get_engine()
    result = await engine.autonomous_content_factory(goal, horizon, budget)
    return result


@app.post("/features/amplify")
async def amplify(payload: Dict[str, Any]):
    source = payload.get("source", "")
    platforms = payload.get("platforms", ["blog", "linkedin", "twitter"])
    motion = payload.get("motion", False)
    if not source:
        raise HTTPException(status_code=400, detail="source is required")
    return {
        "source": source,
        "platforms": platforms,
        "motion_variants": motion,
        "status": "would_amplify",
    }


@app.get("/health")
async def health():
    return {"status": "healthy"}


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "10000"))
    uvicorn.run(app, host="0.0.0.0", port=port)
