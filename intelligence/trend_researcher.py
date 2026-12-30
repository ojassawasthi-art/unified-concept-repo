#!/usr/bin/env python3
"""
Trend Researcher — Unified trend research with platform intelligence.

Provides trend discovery, analysis, and monitoring across platforms.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from enum import Enum
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from viralmind_adapter import ViralMindAdapter, TrendResult, Provider  # noqa: E402


class Timeframe(Enum):
    HOUR = "1h"
    DAY = "24h"
    WEEK = "7d"
    MONTH = "30d"
    QUARTER = "90d"


class Platform(Enum):
    ALL = "all"
    LINKEDIN = "linkedin"
    TWITTER = "twitter"
    YOUTUBE = "youtube"
    TIKTOK = "tiktok"
    REDDIT = "reddit"
    GOOGLE_TRENDS = "google_trends"
    BLOG = "blog"


@dataclass
class TrendConfig:
    """Configuration for trend research."""
    default_platform: Platform = Platform.ALL
    default_timeframe: Timeframe = Timeframe.WEEK
    max_trends: int = 20
    min_confidence: float = 0.6
    include_related: bool = True


@dataclass
class Trend:
    """Structured trend representation."""
    topic: str
    angle: str
    platform: str
    volume: int
    growth_rate: float
    confidence: float
    related_keywords: List[str]
    demographic_insights: Dict
    content_angles: List[str]
    viral_potential: float


class TrendResearcher:
    """
    Unified trend researcher with platform intelligence.
    
    Features:
    - Multi-platform trend discovery (LinkedIn, Twitter, YouTube, TikTok, Reddit, Google Trends)
    - Semantic trend analysis with angles
    - Viral potential scoring
    - Content angle generation
    - Demographic insights
    - Real-time monitoring
    - Historical trend analysis
    """
    
    def __init__(self, config: Optional[Any] = None):
        self.config = config or TrendConfig()
        self._adapter = None
    
    def _get_adapter(self):
        if not hasattr(self, '_adapter') or self._adapter is None:
            from viralmind_adapter import ViralMindAdapter
            self._adapter = ViralMindAdapter()
            if not self._adapter.is_available():
                self._adapter.initialize()
        return self._adapter
    
    def research(self, topic: str, platform: Optional[str] = None, 
                 timeframe: Optional[str] = None) -> List[Trend]:
        """Research trends for a topic."""
        adapter = self._get_adapter()
        platform = platform or self.config.default_platform.value
        timeframe = timeframe or self.config.default_timeframe.value
        
        result = adapter.research_trends(topic, platform, timeframe)
        
        trends = []
        for t in result.trends:
            trend = Trend(
                topic=t.get("topic", ""),
                angle=t.get("angle", ""),
                platform=t.get("platform", platform),
                volume=t.get("volume", 0),
                growth_rate=t.get("growth_rate", 0.0),
                confidence=t.get("confidence", 0.0),
                related_keywords=t.get("related_keywords", []),
                demographic_insights=t.get("demographic_insights", {}),
                content_angles=t.get("content_angles", []),
                viral_potential=t.get("viral_potential", 0.0),
            )
            if trend.confidence >= self.config.min_confidence:
                trends.append(trend)
        
        # Sort by viral potential * confidence
        trends.sort(key=lambda t: t.viral_potential * t.confidence, reverse=True)
        return trends[:self.config.max_trends]
    
    def get_trending(self, platform: Optional[str] = None, 
                     limit: Optional[int] = None) -> List[Trend]:
        """Get currently trending topics."""
        adapter = self._get_adapter()
        platform = platform or self.config.default_platform.value
        limit = limit or self.config.max_trends
        
        raw_trends = adapter.get_trending_topics(platform, limit)
        
        trends = []
        for t in raw_trends:
            trend = Trend(
                topic=t.get("topic", ""),
                angle=t.get("angle", ""),
                platform=t.get("platform", platform),
                volume=t.get("volume", 0),
                growth_rate=t.get("growth_rate", 0.0),
                confidence=t.get("confidence", 0.0),
                related_keywords=t.get("related_keywords", []),
                demographic_insights=t.get("demographic_insights", {}),
                content_angles=t.get("content_angles", []),
                viral_potential=t.get("viral_potential", 0.0),
            )
            if trend.confidence >= self.config.min_confidence:
                trends.append(trend)
        
        trends.sort(key=lambda t: t.viral_potential * t.confidence, reverse=True)
        return trends[:limit]
    
    def research_for_viral_blog(self, topic: str, platforms: List[str] = None) -> List[Trend]:
        """Research trends specifically for viral blog content."""
        platforms = platforms or ["blog", "linkedin", "twitter"]
        all_trends = []
        
        for platform in platforms:
            trends = self.research(topic, platform=platform, timeframe="7d")
            all_trends.extend(trends)
        
        # Deduplicate by topic
        seen = set()
        unique = []
        for t in all_trends:
            key = t.topic.lower()
            if key not in seen:
                seen.add(key)
                unique.append(t)
        
        unique.sort(key=lambda t: t.viral_potential * t.confidence, reverse=True)
        return unique[:self.config.max_trends]
    
    def get_viral_angles(self, topic: str, platform: str = "blog") -> List[str]:
        """Get viral content angles for a topic."""
        trends = self.research(topic, platform=platform)
        angles = []
        for t in trends:
            angles.extend(t.content_angles)
            if t.angle:
                angles.append(t.angle)
        return list(dict.fromkeys(angles))  # Deduplicate preserving order
    
    def get_viral_potential(self, topic: str, platform: str = "blog") -> float:
        """Get overall viral potential score for topic."""
        trends = self.research(topic, platform=platform)
        if not trends:
            return 0.0
        return max(t.viral_potential for t in trends)


if __name__ == "__main__":
    researcher = TrendResearcher()
    
    print("=== Trending Topics ===")
    trends = researcher.get_trending(limit=5)
    for t in trends:
        print(f"  {t.topic} ({t.platform}) - viral: {t.viral_potential:.2f}, conf: {t.confidence:.2f}")
    
    print("\n=== Research: AI Marketing ===")
    trends = researcher.research("AI marketing", platform="linkedin")
    for t in trends[:3]:
        print(f"  {t.topic} - angle: {t.angle[:60]}...")
        print(f"    viral: {t.viral_potential:.2f}, conf: {t.confidence:.2f}")
        print(f"    angles: {t.content_angles[:3]}")