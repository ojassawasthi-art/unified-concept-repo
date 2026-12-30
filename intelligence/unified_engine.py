#!/usr/bin/env python3
"""
Unified Intelligence Engine — Single entry point for all ViralMind intelligence.

Provides unified API wrapping: viral scoring, psychology, trend research,
platform intelligence, content studio, branding, LLM routing, local engine, persistence.
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Union
from dataclasses import dataclass
import asyncio

sys.path.insert(0, str(Path(__file__).parent))
from viralmind_adapter import ViralMindAdapter, Provider, ViralScoreResult, TrendResult, ContentDraft  # noqa: E402


@dataclass
class IntelligenceRequest:
    """Unified intelligence request."""
    action: str  # score, research, create, optimize, analyze, route, store, retrieve
    payload: Dict
    context: Optional[Dict] = None
    options: Optional[Dict] = None


@dataclass
class IntelligenceResponse:
    """Unified intelligence response."""
    success: bool
    action: str
    result: Any
    metadata: Dict
    error: Optional[str] = None


class UnifiedEngine:
    """
    Unified Intelligence Engine — Single entry point for all intelligence operations.
    
    Wraps ViralMindAdapter and provides unified async interface with:
    - Request routing and validation
    - Caching and batching
    - Error handling and retries
    - Metrics and observability
    - Plugin system for extensions
    """
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or {}
        self.adapter = None
        self._cache: Dict[str, Any] = {}
        self._metrics: Dict[str, int] = {
            "requests": 0,
            "errors": 0,
            "cache_hits": 0,
            "cache_misses": 0,
        }
        self._plugins: Dict[str, Any] = {}
    
    async def initialize(self) -> bool:
        """Initialize engine and adapter."""
        from viralmind_adapter import ViralMindAdapter
        self.adapter = ViralMindAdapter()
        return self.adapter.initialize()
    
    def is_ready(self) -> bool:
        return self.adapter is not None and self.adapter.is_available()
    
    async def process(self, request: IntelligenceRequest) -> IntelligenceResponse:
        """Process a unified intelligence request."""
        self._metrics["requests"] += 1
        
        if not self.adapter or not self.adapter.is_available():
            return IntelligenceResponse(
                success=False,
                action=request.action,
                result=None,
                metadata={},
                error="Adapter not available"
            )
        
        try:
            result = await self._route_request(request)
            return IntelligenceResponse(
                success=True,
                action=request.action,
                result=result,
                metadata={"cached": False}
            )
        except Exception as e:
            self._metrics["errors"] += 1
            return IntelligenceResponse(
                success=False,
                action=request.action,
                result=None,
                metadata={},
                error=str(e)
            )
    
    async def _route_request(self, request: IntelligenceRequest) -> Any:
        action = request.action
        payload = request.payload
        options = request.options or {}
        
        # Viral Scoring
        if action == "score":
            return await self._score_content(payload, options)
        
        # Trend Research
        elif action == "research":
            return await self._research_trends(payload, options)
        
        elif action == "trending":
            return await self._get_trending(payload, options)
        
        # Content Creation
        elif action == "create":
            return await self._create_content(payload, options)
        
        # Platform Optimization
        elif action == "optimize":
            return await self._optimize_platform(payload, options)
        
        # Psychology Analysis
        elif action == "analyze":
            return await self._analyze_psychology(payload, options)
        
        # LLM Routing
        elif action == "route":
            return await self._route_llm(payload, options)
        
        # Persistence
        elif action == "store":
            return await self._store_data(payload, options)
        
        elif action == "retrieve":
            return await self._retrieve_data(payload, options)
        
        else:
            raise ValueError(f"Unknown action: {action}")
    
    # --- Action Handlers ---
    
    async def _score_content(self, payload: Dict, options: Dict) -> ViralScoreResult:
        content = payload.get("content", "")
        platform = payload.get("platform", "blog")
        batch = payload.get("batch", False)
        
        if batch:
            contents = payload.get("contents", [])
            return self.adapter.score_batch(contents, platform)
        else:
            return self.adapter.score_content(content, platform)
    
    async def _research_trends(self, payload: Dict, options: Dict) -> TrendResult:
        topic = payload.get("topic", "")
        platform = payload.get("platform", "all")
        timeframe = payload.get("timeframe", "7d")
        return self.adapter.research_trends(topic, platform, timeframe)
    
    async def _get_trending(self, payload: Dict, options: Dict) -> List[Dict]:
        platform = payload.get("platform", "all")
        limit = payload.get("limit", 10)
        return self.adapter.get_trending_topics(platform, limit)
    
    async def _create_content(self, payload: Dict, options: Dict) -> ContentDraft:
        brief = payload.get("brief", {})
        platform = payload.get("platform", "blog")
        batch = payload.get("batch", False)
        
        if batch:
            briefs = payload.get("briefs", [])
            return self.adapter.create_content_batch(briefs, platform)
        else:
            return self.adapter.create_content(brief, platform)
    
    async def _optimize_platform(self, payload: Dict, options: Dict) -> ContentDraft:
        content = payload.get("content", "")
        platform = payload.get("platform", "blog")
        return self.adapter.optimize_for_platform(content, platform)
    
    async def _analyze_psychology(self, payload: Dict, options: Dict) -> Dict:
        content = payload.get("content", "")
        persona_id = payload.get("persona_id")
        return self.adapter.analyze_psychology(content, persona_id)
    
    async def _route_llm(self, payload: Dict, options: Dict) -> str:
        prompt = payload.get("prompt", "")
        provider_str = payload.get("provider")
        provider = Provider(provider_str) if provider_str else None
        model = payload.get("model")
        return self.adapter.route_llm_call(prompt, provider, model, **payload.get("kwargs", {}))
    
    async def _store_data(self, payload: Dict, options: Dict) -> bool:
        key = payload.get("key")
        value = payload.get("value")
        ttl = payload.get("ttl")
        return self.adapter.store(key, value, ttl)
    
    async def _retrieve_data(self, payload: Dict, options: Dict) -> Any:
        key = payload.get("key")
        return self.adapter.retrieve(key)
    
    # --- High-level Workflows ---
    
    async def viral_blog_pipeline(self, topic: str, platforms: List[str] = None, 
                                  brand_voice: Optional[str] = None,
                                  viral_threshold: float = 0.75) -> Dict:
        """Complete viral blog post pipeline."""
        platforms = platforms or ["blog", "linkedin", "twitter"]
        
        # 1. Research trends
        trends = await self.research_trends({"topic": topic, "platform": "all"})
        
        # 2. Create content brief with viral angles
        brief = {
            "topic": topic,
            "platforms": platforms,
            "brand_voice": brand_voice,
            "viral_angles": [t.get("angle", "") for t in trends.trends[:3]],
            "psychological_hooks": self.adapter.get_psychological_hooks("growth"),
            "viral_threshold": viral_threshold,
        }
        
        # 3. Create content
        drafts = {}
        for platform in platforms:
            brief["platform"] = platform
            draft = await self.create_content({"brief": brief, "platform": platform})
            drafts[platform] = draft
        
        # 4. Score and optimize
        results = {}
        for platform, draft in drafts.items():
            score = await self.score_content({"content": draft.content, "platform": platform})
            if score.score < viral_threshold:
                optimized = await self.optimize_platform({"content": draft.content, "platform": platform})
                drafts[platform] = optimized
                score = await self.score_content({"content": optimized.content, "platform": platform})
            results[platform] = {
                "content": draft.content,
                "viral_score": score.score,
                "breakdown": score.breakdown,
                "triggers": score.psychological_triggers,
            }
        
        return {
            "topic": topic,
            "platforms": results,
            "trends_used": [t.get("topic") for t in trends.trends[:3]],
            "overall_viral_score": sum(r["viral_score"] for r in results.values()) / len(results)
        }
    
    async def autonomous_content_factory(self, goal: str, horizon_days: int = 30,
                                         budget: Optional[float] = None,
                                         brand_constraints: Optional[Dict] = None) -> Dict:
        """Autonomous content factory - decompose goal into executable plan."""
        # This would integrate with the autonomous factory feature
        return {
            "goal": goal,
            "horizon_days": horizon_days,
            "status": "planning",
            "message": "Factory pipeline not fully implemented yet"
        }
    
    def get_metrics(self) -> Dict:
        return self._metrics.copy()
    
    def reset_metrics(self) -> None:
        self._metrics = {k: 0 for k in self._metrics}


# Global engine instance
_engine_instance = None


async def get_engine(config: Optional[Dict] = None) -> 'UnifiedEngine':
    global _engine_instance
    if _engine_instance is None:
        _engine_instance = UnifiedEngine(config)
        await _engine_instance.initialize()
    return _engine_instance


async def main():
    """Test unified engine."""
    engine = await get_engine()
    print(f"Engine ready: {engine.is_ready()}")
    
    if engine.is_ready():
        # Test viral scoring
        result = await engine.process(IntelligenceRequest(
            action="score",
            payload={"content": "AI marketing is transforming how brands connect with audiences.", "platform": "blog"}
        ))
        print(f"Score result: {result.result.score if result.success else result.error}")
        
        # Test trend research
        result = await engine.process(IntelligenceRequest(
            action="research",
            payload={"topic": "AI marketing", "platform": "linkedin"}
        ))
        print(f"Trends found: {len(result.result.trends) if result.success else result.error}")


if __name__ == "__main__":
    asyncio.run(main())