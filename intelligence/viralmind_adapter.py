#!/usr/bin/env python3
"""
ViralMind Adapter — Adapts ViralMindAi-v.2 components to unified intelligence interface.

Provides unified access to: viral scoring, psychology, trend research, platform intelligence,
content studio, multi-provider LLM routing, local engine, and persistence.
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Union
from dataclasses import dataclass
from enum import Enum
import json

# Add viralmind-core to path
VIRALMIND_CORE = Path(__file__).parent.parent / "intelligence" / "viralmind-core"
sys.path.insert(0, str(VIRALMIND_CORE))

# Try to import viralmind components
try:
    from viral_scoring import ViralScorer as VMViralScorer
    from psychology_growth import PsychologyEngine
    from trend_research import TrendResearcher as VMTrendResearcher
    from platform_intelligence import PlatformIntelligence
    from content_studio import ContentStudio
    from branding_agency import BrandingAgency
    from local_engine import LocalEngine
    from router import LLMRouter
    from store import Store
    from schemas import *
    VIRALMIND_AVAILABLE = True
except ImportError as e:
    VIRALMIND_AVAILABLE = False
    IMPORT_ERROR = str(e)


class Provider(Enum):
    OPENAI = "openai"
    ANTHROPIC = "anthropic"
    GEMINI = "gemini"
    NEMOTRON = "nemotron"
    LOCAL = "local"


@dataclass
class ViralScoreResult:
    score: float
    breakdown: Dict[str, float]
    psychological_triggers: List[str]
    platform_scores: Dict[str, float]
    recommendations: List[str]


@dataclass
class TrendResult:
    trends: List[Dict]
    platform: str
    timeframe: str
    confidence: float


@dataclass
class ContentDraft:
    content: str
    platform: str
    viral_score: float
    psychological_hooks: List[str]
    metadata: Dict


class ViralMindAdapter:
    """Unified adapter for ViralMindAi-v.2 components."""
    
    def __init__(self):
        self.viralmind_core_path = Path(__file__).parent.parent / "intelligence" / "viralmind-core"
        self._components: Dict[str, Any] = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        """Initialize all ViralMind components."""
        if self._initialized:
            return True
        
        if not VIRALMIND_AVAILABLE:
            print(f"Warning: ViralMind components not available: {IMPORT_ERROR}", file=sys.stderr)
            return False
        
        try:
            self._components['viral_scorer'] = VMViralScorer()
            self._components['psychology'] = PsychologyEngine()
            self._components['trend_researcher'] = VMTrendResearcher()
            self._components['platform_intel'] = PlatformIntelligence()
            self._components['content_studio'] = ContentStudio()
            self._components['branding_agency'] = BrandingAgency()
            self._components['local_engine'] = LocalEngine()
            self._components['router'] = LLMRouter()
            self._components['store'] = Store()
            self._initialized = True
            return True
        except Exception as e:
            print(f"Failed to initialize ViralMind components: {e}", file=sys.stderr)
            return False
    
    def is_available(self) -> bool:
        return VIRALMIND_AVAILABLE and self._initialized
    
    def get_component(self, name: str) -> Any:
        """Get raw ViralMind component."""
        if not self._initialized:
            self.initialize()
        return self._components.get(name)
    
    # Viral Scoring
    def score_content(self, content: str, platform: str = "blog") -> ViralScoreResult:
        """Score content for viral potential."""
        if not self.initialize():
            return ViralScoreResult(0.0, {}, [], {}, [])
        
        scorer = self._components['viral_scorer']
        raw_result = scorer.score(content, platform=platform)
        
        return ViralScoreResult(
            score=raw_result.get('score', 0.0),
            breakdown=raw_result.get('breakdown', {}),
            psychological_triggers=raw_result.get('triggers', []),
            platform_scores=raw_result.get('platform_scores', {}),
            recommendations=raw_result.get('recommendations', [])
        )
    
    def score_batch(self, contents: List[str], platform: str = "blog") -> List[ViralScoreResult]:
        """Score multiple content pieces."""
        return [self.score_content(c, platform) for c in contents]
    
    # Psychology
    def analyze_psychology(self, content: str, persona_id: Optional[str] = None) -> Dict:
        """Analyze psychological triggers in content."""
        if not self.initialize():
            return {}
        
        psych = self._components['psychology']
        return psych.analyze(content, persona_id=persona_id)
    
    def get_psychological_hooks(self, archetype: str) -> List[str]:
        """Get recommended psychological hooks for archetype."""
        if not self.initialize():
            return []
        
        psych = self._components['psychology']
        return psych.get_hooks_for_archetype(archetype)
    
    # Trend Research
    def research_trends(self, topic: str, platform: str = "all", timeframe: str = "7d") -> TrendResult:
        """Research current trends for topic."""
        if not self.initialize():
            return TrendResult([], platform, timeframe, 0.0)
        
        researcher = self._components['trend_researcher']
        raw = researcher.research(topic, platform=platform, timeframe=timeframe)
        
        return TrendResult(
            trends=raw.get('trends', []),
            platform=platform,
            timeframe=timeframe,
            confidence=raw.get('confidence', 0.0)
        )
    
    def get_trending_topics(self, platform: str = "all", limit: int = 10) -> List[Dict]:
        """Get currently trending topics."""
        if not self.initialize():
            return []
        
        researcher = self._components['trend_researcher']
        return researcher.get_trending(platform=platform, limit=limit)
    
    # Platform Intelligence
    def get_platform_intelligence(self, platform: str) -> Dict:
        """Get platform-specific intelligence (algorithms, best practices, etc.)."""
        if not self.initialize():
            return {}
        
        intel = self._components['platform_intel']
        return intel.get_platform_data(platform)
    
    def optimize_for_platform(self, content: str, platform: str) -> ContentDraft:
        """Optimize content for specific platform."""
        if not self.initialize():
            return ContentDraft(content, platform, 0.0, [], {})
        
        intel = self._components['platform_intel']
        optimized = intel.optimize(content, platform)
        
        viral_score = self.score_content(optimized, platform).score
        
        return ContentDraft(
            content=optimized,
            platform=platform,
            viral_score=viral_score,
            psychological_hooks=[],
            metadata={"platform": platform, "optimized": True}
        )
    
    # Content Studio
    def create_content(self, brief: Dict, platform: str = "blog") -> ContentDraft:
        """Create content from brief using content studio."""
        if not self.initialize():
            return ContentDraft("", platform, 0.0, [], {})
        
        studio = self._components['content_studio']
        raw = studio.create(brief, platform=platform)
        
        viral_score = self.score_content(raw.get('content', ''), platform).score
        
        return ContentDraft(
            content=raw.get('content', ''),
            platform=platform,
            viral_score=viral_score,
            psychological_hooks=raw.get('hooks', []),
            metadata=raw.get('metadata', {})
        )
    
    def create_content_batch(self, briefs: List[Dict], platform: str = "blog") -> List[ContentDraft]:
        """Create multiple content pieces."""
        return [self.create_content(b, platform) for b in briefs]
    
    # Branding Agency
    def develop_brand_voice(self, brief: Dict) -> Dict:
        """Develop brand voice using branding agency."""
        if not self.initialize():
            return {}
        
        agency = self._components['branding_agency']
        return agency.develop_voice(brief)
    
    def create_brand_guidelines(self, brand_data: Dict) -> Dict:
        """Create comprehensive brand guidelines."""
        if not self.initialize():
            return {}
        
        agency = self._components['branding_agency']
        return agency.create_guidelines(brand_data)
    
    # LLM Router
    def route_llm_call(self, prompt: str, provider: Optional[Provider] = None, 
                       model: Optional[str] = None, **kwargs) -> str:
        """Route LLM call to optimal provider."""
        if not self.initialize():
            return ""
        
        router = self._components['router']
        return router.route(prompt, provider=provider.value if provider else None, 
                           model=model, **kwargs)
    
    def stream_llm_call(self, prompt: str, provider: Optional[Provider] = None,
                        model: Optional[str] = None, **kwargs):
        """Stream LLM call from provider."""
        if not self.initialize():
            yield ""
            return
        
        router = self._components['router']
        yield from router.stream(prompt, provider=provider.value if provider else None,
                                model=model, **kwargs)
    
    # Local Engine
    def run_local(self, prompt: str, model: str = "default") -> str:
        """Run inference on local engine."""
        if not self.initialize():
            return ""
        
        engine = self._components['local_engine']
        return engine.run(prompt, model=model)
    
    # Persistence
    def store(self, key: str, value: Any, ttl: Optional[int] = None) -> bool:
        """Store data in persistence layer."""
        if not self.initialize():
            return False
        
        store = self._components['store']
        return store.set(key, value, ttl=ttl)
    
    def retrieve(self, key: str) -> Any:
        """Retrieve data from persistence layer."""
        if not self.initialize():
            return None
        
        store = self._components['store']
        return store.get(key)
    
    def query_store(self, pattern: str) -> List[str]:
        """Query keys matching pattern."""
        if not self.initialize():
            return []
        
        store = self._components['store']
        return store.keys(pattern)
    
    # Unified Interface
    def get_capabilities(self) -> List[str]:
        """Return list of available capabilities."""
        return [
            "viral_scoring",
            "psychology_analysis",
            "trend_research",
            "platform_intelligence",
            "content_creation",
            "brand_development",
            "llm_routing",
            "local_inference",
            "persistence",
        ]


# Singleton instance
_adapter_instance: Optional[ViralMindAdapter] = None


def get_adapter() -> ViralMindAdapter:
    """Get singleton adapter instance."""
    global _adapter_instance
    if _adapter_instance is None:
        _adapter_instance = ViralMindAdapter()
    return _adapter_instance


def main():
    """Test adapter."""
    adapter = ViralMindAdapter()
    print(f"ViralMind available: {VIRALMIND_AVAILABLE}")
    if VIRALMIND_AVAILABLE:
        print(f"Initialized: {adapter.initialize()}")
        print(f"Capabilities: {adapter.get_capabilities()}")
        
        # Test viral scoring
        result = adapter.score_content("This is a test blog post about AI marketing.", "blog")
        print(f"Viral score: {result.score}")
        print(f"Triggers: {result.psychological_triggers}")


if __name__ == "__main__":
    main()