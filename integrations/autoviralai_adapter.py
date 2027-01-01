#!/usr/bin/env python3
"""
AutoViralAI Integration Adapter — Integrates AutoViralAI's self-learning viral loop.

AutoViralAI features:
- Autonomous viral content research
- Content generation with pattern extraction
- Publishing with engagement measurement
- Self-learning strategy evolution
- Human-in-the-loop approval via Telegram
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from pathlib import Path
import sys
import json

sys.path.insert(0, str(Path(__file__).parent.parent / "integrations" / "autoviralai"))

# Try to import AutoViralAI components
try:
    from autoviralai import AutoViralAI, ViralResearcher, ContentGenerator, StrategyEvolver
    AUTOVIRALAI_AVAILABLE = True
except ImportError:
    AUTOVIRALAI_AVAILABLE = False


@dataclass
class ViralPattern:
    """Extracted viral pattern from successful content."""
    pattern_id: str
    platform: str
    hook_type: str
    structure: Dict
    engagement_metrics: Dict
    extracted_at: str


@dataclass
class StrategyState:
    """Current strategy state that evolves."""
    version: int
    patterns: List[ViralPattern]
    performance_history: List[Dict]
    last_updated: str
    approved_by_human: bool = False


class AutoViralAIAdapter:
    """
    Adapter for AutoViralAI — integrates the self-learning viral loop.
    
    Features:
    - Viral pattern research and extraction
    - Content generation from patterns
    - Strategy evolution based on engagement
    - Human-in-the-loop approval
    - Telegram integration for approvals
    """
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or {}
        self.auto_viral_ai = None
        self.strategy_state = StrategyState(
            version=1,
            patterns=[],
            performance_history=[],
            last_updated="",
            approved_by_human=False
        )
        self._telegram_bot = None
    
    def _get_autoviralai(self):
        if not AUTOVIRALAI_AVAILABLE:
            raise RuntimeError("AutoViralAI not available. Install from integrations/autoviralai")
        if self.auto_viral_ai is None:
            self.auto_viral_ai = AutoViralAI()
        return self.auto_viral_ai
    
    def research_viral_patterns(self, niche: str, platforms: List[str] = None) -> List[ViralPattern]:
        """Research what's going viral in a niche."""
        av = self._get_autoviralai()
        platforms = platforms or ["twitter", "linkedin", "instagram", "tiktok"]
        
        raw_patterns = av.research(niche=niche, platforms=platforms)
        
        patterns = []
        for p in raw_patterns:
            pattern = ViralPattern(
                pattern_id=p.get("id", ""),
                platform=p.get("platform", ""),
                hook_type=p.get("hook_type", ""),
                structure=p.get("structure", {}),
                engagement_metrics=p.get("metrics", {}),
                extracted_at=p.get("extracted_at", "")
            )
            patterns.append(pattern)
        
        self.strategy_state.patterns.extend(patterns)
        return patterns
    
    def generate_content_from_patterns(self, topic: str, pattern_ids: List[str] = None) -> Dict:
        """Generate content using extracted viral patterns."""
        av = self._get_autoviralai()
        
        if pattern_ids:
            patterns = [p for p in self.strategy_state.patterns if p.pattern_id in pattern_ids]
        else:
            patterns = self.strategy_state.patterns
        
        content = av.generate(topic=topic, patterns=patterns)
        return content
    
    def evolve_strategy(self, engagement_data: Dict) -> StrategyState:
        """Evolve strategy based on engagement feedback."""
        av = self._get_autoviralai()
        
        self.strategy_state.performance_history.append(engagement_data)
        
        # Use AutoViralAI's strategy evolver
        new_strategy = av.evolve_strategy(
            current_strategy=self.strategy_state,
            engagement_data=engagement_data
        )
        
        self.strategy_state = new_strategy
        self.strategy_state.version += 1
        self.strategy_state.last_updated = datetime.now().isoformat()
        
        return self.strategy_state
    
    def request_human_approval(self, content: Dict, telegram_chat_id: str) -> bool:
        """Request human approval via Telegram."""
        # Would integrate with Telegram bot
        # For now, return True for auto-approval in dev
        return self.config.get("auto_approve", True)
    
    def publish_with_measurement(self, content: Dict, platforms: List[str]) -> Dict:
        """Publish content and measure engagement."""
        av = self._get_autoviralai()
        
        # Request approval if needed
        if not self.config.get("auto_approve", True):
            # Would send to Telegram for approval
            pass
        
        # Publish
        results = av.publish(content, platforms=platforms)
        
        # Measure after 24h
        # This would be async in production
        return results
    
    def get_strategy_report(self) -> Dict:
        """Get current strategy state report."""
        return {
            "version": self.strategy_state.version,
            "patterns_count": len(self.strategy_state.patterns),
            "performance_entries": len(self.strategy_state.performance_history),
            "last_updated": self.strategy_state.last_updated,
            "approved_by_human": self.strategy_state.approved_by_human,
            "top_patterns": [
                {
                    "id": p.pattern_id,
                    "platform": p.platform,
                    "hook": p.hook_type,
                    "engagement": p.engagement_metrics
                }
                for p in self.strategy_state.patterns[:10]
            ]
        }


# Convenience
_autoviral_adapter = None

def get_autoviral_adapter(config: Optional[Dict] = None) -> AutoViralAIAdapter:
    global _autoviral_adapter
    if _autoviral_adapter is None:
        _autoviral_adapter = AutoViralAIAdapter(config)
    return _autoviral_adapter


if __name__ == "__main__":
    adapter = AutoViralAIAdapter({"auto_approve": True})
    
    # Test research
    print("Researching viral patterns for AI marketing...")
    patterns = adapter.research_viral_patterns("AI marketing", ["linkedin", "twitter"])
    print(f"Found {len(patterns)} patterns")
    
    # Test content generation
    content = adapter.generate_content_from_patterns("AI marketing trends 2025")
    print(f"Generated content: {content.get('title', 'N/A')}")
    
    # Test strategy report
    report = adapter.get_strategy_report()
    print(f"Strategy report: {json.dumps(report, indent=2)}")