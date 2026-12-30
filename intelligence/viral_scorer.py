#!/usr/bin/env python3
"""
Viral Scorer — Unified viral scoring with psychology integration.

Provides viral scoring with psychological trigger analysis, platform-specific
scoring, and actionable recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional
from dataclasses import dataclass
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from viralmind_adapter import ViralMindAdapter, ViralScoreResult, Provider  # noqa: E402


@dataclass
class ScoringConfig:
    """Configuration for viral scoring."""
    platform: str = "blog"
    include_psychology: bool = True
    include_recommendations: bool = True
    viral_threshold: float = 0.75
    batch_size: int = 10


class ViralScorer:
    """
    Unified viral scorer with psychology integration.
    
    Features:
    - Multi-platform scoring (blog, linkedin, twitter, youtube, tiktok)
    - Psychological trigger analysis
    - Viral hook detection
    - Platform-specific optimization recommendations
    - Batch scoring for efficiency
    - A/B variant comparison
    """
    
    def __init__(self, config: Optional[ScoringConfig] = None):
        self.config = config or ScoringConfig()
        self.adapter = None
        self._cache: Dict[str, any] = {}
    
    def _get_adapter(self) -> 'ViralMindAdapter':
        if not hasattr(self, '_adapter') or self._adapter is None:
            from viralmind_adapter import ViralMindAdapter
            self._adapter = ViralMindAdapter()
            if not self._adapter.is_available():
                self._adapter.initialize()
        return self._adapter
    
    def score(self, content: str, platform: Optional[str] = None) -> Dict:
        """Score single content piece."""
        adapter = self._get_adapter()
        platform = platform or self.config.platform
        result = adapter.score_content(content, platform)
        
        return {
            "score": result.score,
            "breakdown": result.breakdown,
            "psychological_triggers": result.psychological_triggers,
            "platform_scores": result.platform_scores,
            "recommendations": result.recommendations,
            "viral_threshold": self.config.viral_threshold,
            "is_viral": result.score >= self.config.viral_threshold,
        }
    
    def score_batch(self, contents: List[str], platform: Optional[str] = None) -> List[Dict]:
        """Score multiple content pieces efficiently."""
        platform = platform or self.config.platform
        adapter = self._get_adapter()
        results = adapter.score_batch(contents, platform)
        
        return [{
            "score": r.score,
            "breakdown": r.breakdown,
            "psychological_triggers": r.psychological_triggers,
            "platform_scores": r.platform_scores,
            "recommendations": r.recommendations,
            "is_viral": r.score >= self.config.viral_threshold,
        } for r in results]
    
    def compare_variants(self, variants: Dict[str, str], platform: Optional[str] = None) -> Dict:
        """Compare A/B/C variants and return best."""
        platform = platform or self.config.platform
        scores = {}
        
        for name, content in variants.items():
            result = self.score(content, platform)
            scores[name] = result["score"]
        
        best = max(scores, key=scores.get) if scores else None
        
        return {
            "scores": scores,
            "best_variant": best,
            "best_score": scores.get(best, 0),
            "all_viral": all(s >= self.config.viral_threshold for s in scores.values()),
        }
    
    def get_recommendations(self, score_result: Dict) -> List[str]:
        """Get actionable recommendations from score result."""
        recommendations = score_result.get("recommendations", [])
        
        # Add platform-specific recommendations
        platform_scores = score_result.get("platform_scores", {})
        for platform, score in platform_scores.items():
            if score < 0.7:
                recommendations.append(f"Optimize for {platform}: current score {score:.2f}")
        
        # Add psychology-based recommendations
        triggers = score_result.get("psychological_triggers", [])
        if "authority" not in triggers:
            recommendations.append("Add authority signals (credentials, case studies)")
        if "social_proof" not in triggers:
            recommendations.append("Add social proof (testimonials, metrics, logos)")
        if "scarcity" not in triggers:
            recommendations.append("Add scarcity elements (limited time, exclusive access)")
        
        return recommendations
    
    def get_viral_hooks(self, archetype: str = "growth") -> List[str]:
        """Get recommended viral hooks for archetype."""
        hooks_map = {
            "growth": ["question", "bold_claim", "data", "framework", "contrarian"],
            "analytical": ["data", "framework", "methodology", "evidence"],
            "visionary": ["vision", "future", "bold_claim", "possibility"],
            "empathetic": ["story", "relatability", "vulnerability", "transformation"],
            "authority": ["credentials", "credentials", "case_study", "expert_opinion"],
            "balanced": ["question", "data", "story", "framework", "bold_claim"],
        }
        return hooks_map.get(archetype, hooks_map["balanced"])
    
    def is_viral(self, content: str, platform: Optional[str] = None, 
                 threshold: Optional[float] = None) -> bool:
        """Quick viral check."""
        result = self.score(content, platform)
        threshold = threshold or self.config.viral_threshold
        return result["score"] >= threshold


# Convenience functions
_default_scorer: 'ViralScorer' = None


def get_scorer(config: Optional['ScoringConfig'] = None) -> 'ViralScorer':
    global _default_scorer
    if _default_scorer is None:
        _default_scorer = ViralScorer(config)
    return _default_scorer


def score(content: str, platform: str = "blog") -> Dict:
    return get_scorer().score(content, platform)


def score_batch(contents: List[str], platform: str = "blog") -> List[Dict]:
    return get_scorer().score_batch(contents, platform)


def compare_variants(variants: Dict[str, str], platform: str = "blog") -> Dict:
    return get_scorer().compare_variants(variants, platform)


def get_viral_hooks(archetype: str = "growth") -> List[str]:
    return get_scorer().get_viral_hooks(archetype)


def is_viral(content: str, platform: str = "blog", threshold: float = 0.75) -> bool:
    return get_scorer().is_viral(content, platform, threshold)


if __name__ == "__main__":
    # Quick test
    scorer = ViralScorer()
    
    test_content = """
    AI marketing is revolutionizing how brands connect with customers. 
    Our data shows 340% ROI increase for brands using AI-powered personalization.
    The secret? Combining predictive analytics with emotional storytelling.
    """
    
    result = scorer.score(test_content, "blog")
    print(f"Score: {result['score']:.3f}")
    print(f"Is viral: {result['is_viral']}")
    print(f"Triggers: {result['psychological_triggers']}")
    print(f"Recommendations: {result['recommendations']}")