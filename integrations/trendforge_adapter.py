#!/usr/bin/env python3
"""
TrendForge AI Adapter — Integrates TrendForge AI's trend detection and content optimization.

TrendForge AI features:
- Real-time trend detection across platforms
- Content optimization for viral potential
- Competitive intelligence
- Content gap analysis
- Predictive trend forecasting
- Cross-platform trend correlation
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent / "TrendForge-AI-"))

try:
    from trendforge import TrendForge, TrendDetector, ContentOptimizer, CompetitiveIntel
    TRENDFORGE_AVAILABLE = True
except ImportError:
    TRENDFORGE_AVAILABLE = False


class TrendForgeAdapter:
    """
    Adapter for TrendForge AI — trend detection and content optimization.
    
    Features:
    - Real-time trend detection across platforms
    - Content optimization for viral potential
    - Competitive intelligence gathering
    - Content gap analysis
    - Predictive trend forecasting
    - Cross-platform trend correlation
    - Viral content DNA analysis
    """
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or {}
        self.trendforge = None
    
    def _get_trendforge(self):
        if not TRENDFORGE_AVAILABLE:
            raise RuntimeError("TrendForge not available. Install from integrations/TrendForge-AI-")
        if self.trendforge is None:
            self.trendforge = TrendForge()
        return self.trendforge
    
    def detect_trends(self, niche: str, platforms: List[str] = None, 
                      timeframe: str = "24h") -> Dict:
        """Detect real-time trends in a niche."""
        tf = self._get_trendforge()
        platforms = platforms or ["twitter", "linkedin", "reddit", "youtube", "tiktok"]
        
        trends = tf.detect_trends(
            niche=niche,
            platforms=platforms,
            timeframe=timeframe,
        )
        
        return {
            "niche": niche,
            "platforms": platforms,
            "timeframe": timeframe,
            "trends": trends,
            "trend_count": len(trends),
        }
    
    def analyze_content_viral_dna(self, content: str) -> Dict:
        """Analyze content's viral DNA."""
        tf = self._get_trendforge()
        optimizer = tf.get_optimizer()
        
        return optimizer.analyze_viral_dna(content)
    
    def optimize_content(self, content: str, platform: str = "twitter") -> Dict:
        """Optimize content for viral potential."""
        tf = self._get_trendforge()
        optimizer = tf.get_optimizer()
        
        optimized = optimizer.optimize(
            content=content,
            platform=platform,
        )
        
        return {
            "original": content,
            "optimized": optimized,
            "improvements": optimizer.get_improvements(content, optimized),
        }
    
    def competitive_intelligence(self, competitors: List[str], 
                                  metrics: List[str] = None) -> Dict:
        """Gather competitive intelligence."""
        tf = self._get_trendforge()
        intel = tf.get_competitive_intel()
        
        metrics = metrics or ["engagement", "growth", "content_strategy", "posting_frequency"]
        
        return intel.analyze(competitors=competitors, metrics=metrics)
    
    def content_gap_analysis(self, topic: str, our_content: List[str] = None,
                             competitors: List[str] = None) -> Dict:
        """Analyze content gaps vs competitors."""
        tf = self._get_trendforge()
        intel = tf.get_competitive_intel()
        
        return intel.content_gap_analysis(
            topic=topic,
            our_content=our_content,
            competitors=competitors,
        )
    
    def predict_trends(self, niche: str, forecast_days: int = 30) -> Dict:
        """Predict future trends."""
        tf = self._get_trendforge()
        detector = tf.get_detector()
        
        return detector.predict_trends(
            niche=niche,
            forecast_days=forecast_days,
        )
    
    def cross_platform_correlation(self, topic: str, platforms: List[str] = None) -> Dict:
        """Find cross-platform trend correlations."""
        tf = self._get_trendforge()
        detector = tf.get_detector()
        
        platforms = platforms or ["twitter", "linkedin", "reddit", "youtube", "tiktok"]
        
        return detector.cross_platform_correlation(
            topic=topic,
            platforms=platforms,
        )
    
    def viral_content_dna(self, content: str) -> Dict:
        """Extract viral DNA from content."""
        tf = self._get_trendforge()
        optimizer = tf.get_optimizer()
        
        dna = optimizer.extract_viral_dna(content)
        
        return {
            "hooks": dna.get("hooks", []),
            "structure": dna.get("structure", {}),
            "emotional_triggers": dna.get("emotional_triggers", []),
            "viral_score": dna.get("viral_score", 0),
            "platform_fit": dna.get("platform_fit", {}),
        }
    
    def forecast_viral_potential(self, content_ideas: List[str]) -> Dict:
        """Forecast viral potential of content ideas."""
        tf = self._get_trendforge()
        optimizer = tf.get_optimizer()
        
        results = []
        for idea in content_ideas:
            potential = optimizer.forecast_viral_potential(idea)
            results.append({
                "idea": idea,
                "viral_potential": potential,
            })
        
        results.sort(key=lambda x: x["viral_potential"], reverse=True)
        return {"ranked_ideas": results}
    
    def generate_trend_report(self, niche: str, period: str = "7d") -> Dict:
        """Generate comprehensive trend report."""
        tf = self._get_trendforge()
        
        report = tf.generate_report(
            niche=niche,
            period=period,
        )
        
        return {
            "niche": niche,
            "period": period,
            "top_trends": report.get("top_trends", []),
            "emerging_topics": report.get("emerging_topics", []),
            "declining_topics": report.get("declining_topics", []),
            "platform_breakdown": report.get("platform_breakdown", {}),
            "content_opportunities": report.get("content_opportunities", []),
            "generated_at": datetime.now().isoformat(),
        }


if __name__ == "__main__":
    adapter = TrendForgeAdapter()
    
    print("TrendForge Adapter initialized")
    
    # Test viral DNA analysis
    print("\nAnalyzing viral DNA...")
    dna = adapter.viral_content_dna("AI marketing is revolutionizing how brands connect with customers...")
    print(f"Viral score: {dna.get('viral_score', 0)}")
    print(f"Hooks: {dna.get('hooks', [])}")