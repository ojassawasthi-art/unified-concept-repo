#!/usr/bin/env python3
"""
SocialFlow Adapter — Integrates SocialFlow's 6-agent autonomous social media CMO.

SocialFlow features:
- 6-agent pipeline: Scout → Planner → Creator → Reviewer → Publisher → Analyst
- 12 platform support
- News discovery (HN, RSS, GitHub, trends)
- Brand voice management
- Image generation
- Autonomous scheduling and publishing
- Multi-account management
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent / "SocialFlow"))

try:
    from socialflow import SocialFlow, ScoutAgent, PlannerAgent, CreatorAgent
    from socialflow import ReviewerAgent, PublisherAgent, AnalystAgent
    SOCIALFLOW_AVAILABLE = True
except ImportError:
    SOCIALFLOW_AVAILABLE = False


class SocialFlowAgentType(Enum):
    SCOUT = "scout"
    PLANNER = "planner"
    CREATOR = "creator"
    REVIEWER = "reviewer"
    PUBLISHER = "publisher"
    ANALYST = "analyst"


class Platform(Enum):
    TWITTER = "twitter"
    LINKEDIN = "linkedin"
    INSTAGRAM = "instagram"
    FACEBOOK = "facebook"
    TIKTOK = "tiktok"
    YOUTUBE = "youtube"
    REDDIT = "reddit"
    THREADS = "threads"
    MASTODON = "mastodon"
    BLUESKY = "bluesky"
    EMAIL = "email"
    BLOG = "blog"


@dataclass
class SocialFlowConfig:
    platforms: List[Platform] = None
    news_sources: List[str] = None
    brand_voice: str = ""
    auto_publish: bool = False
    multi_account: bool = False
    accounts: Dict[str, Dict] = None
    
    def __post_init__(self):
        if self.platforms is None:
            self.platforms = [Platform.TWITTER, Platform.LINKEDIN, Platform.INSTAGRAM]
        if self.news_sources is None:
            self.news_sources = ["hackernews", "rss", "github_trending", "trending_topics"]


class SocialFlowAgentType(Enum):
    SCOUT = "scout"
    PLANNER = "planner"
    CREATOR = "creator"
    REVIEWER = "reviewer"
    PUBLISHER = "publisher"
    ANALYST = "analyst"


@dataclass
class SocialFlowConfig:
    platforms: List[str] = None
    news_sources: List[str] = None
    brand_voice: str = ""
    auto_publish: bool = False
    multi_account: bool = False
    accounts: Dict[str, Dict] = None
    schedule: Dict[str, str] = None
    
    def __post_init__(self):
        if self.platforms is None:
            self.platforms = ["twitter", "linkedin", "instagram"]
        if self.news_sources is None:
            self.news_sources = ["hackernews", "rss", "github_trending", "trending_topics"]
        if self.schedule is None:
            self.schedule = {"scout": "8 AM, 2 PM, 8 PM"}


class SocialFlowAdapter:
    """
    Adapter for SocialFlow — 6-agent autonomous social media CMO.
    
    Features:
    - 6-agent pipeline: Scout → Planner → Creator → Reviewer → Publisher → Analyst
    - 12 platform support
    - Autonomous news discovery and trend detection
    - Brand voice management
    - Image generation
    - Autonomous scheduling and publishing
    - Multi-account management
    - A/B testing and performance analytics
    """
    
    AGENT_SCHEDULE = {
        "scout": "8 AM, 2 PM, 8 PM",
        "planner": "after_scout",
        "creator": "after_planner",
        "reviewer": "after_creator",
        "publisher": "after_reviewer",
        "analyst": "continuous",
    }
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or SocialFlowConfig()
        self.socialflow = None
        self._agents: Dict[str, Any] = {}
        self._pipeline_state: Dict = {}
    
    def _get_socialflow(self):
        if not SOCIALFLOW_AVAILABLE:
            raise RuntimeError("SocialFlow not available. Install from integrations/SocialFlow")
        if self.socialflow is None:
            self.socialflow = SocialFlow(
                platforms=self.config.platforms,
                news_sources=self.config.news_sources,
                brand_voice=self.config.brand_voice,
                auto_publish=self.config.auto_publish,
                multi_account=self.config.multi_account,
                accounts=self.config.accounts,
            )
        return self.socialflow
    
    def _get_agent(self, agent_type: str):
        if agent_type not in self._agents:
            if agent_type == "scout":
                from socialflow import ScoutAgent
                self._agents[agent_type] = ScoutAgent()
            elif agent_type == "planner":
                from socialflow import PlannerAgent
                self._agents[agent_type] = PlannerAgent()
            elif agent_type == "creator":
                from socialflow import CreatorAgent
                self._agents[agent_type] = CreatorAgent()
            elif agent_type == "reviewer":
                from socialflow import ReviewerAgent
                self._agents[agent_type] = ReviewerAgent()
            elif agent_type == "publisher":
                from socialflow import PublisherAgent
                self._agents[agent_type] = PublisherAgent()
            elif agent_type == "analyst":
                from socialflow import AnalystAgent
                self._agents[agent_type] = AnalystAgent()
        return self._agents[agent_type]
    
    def run_full_pipeline(self, topic: Optional[str] = None) -> Dict:
        """Run the complete 6-agent pipeline."""
        sf = self._get_socialflow()
        
        if topic:
            # Override scout with specific topic
            return sf.run_pipeline(topic=topic)
        else:
            # Full autonomous run
            return sf.run_autonomous()
    
    def run_scout(self, sources: List[str] = None) -> Dict:
        """Run scout agent to discover trending content."""
        agent = self._get_agent("scout")
        return agent.discover(sources=sources or self.config.news_sources)
    
    def run_planner(self, scout_results: Dict) -> Dict:
        """Run planner to decide what to post."""
        agent = self._get_agent("planner")
        return agent.plan(content_opportunities=scout_results)
    
    def run_creator(self, plan: Dict, brand_voice: str = "") -> Dict:
        """Run creator to generate content."""
        agent = self._get_agent("creator")
        return agent.create(plan=plan, brand_voice=brand_voice or self.config.brand_voice)
    
    def run_reviewer(self, content: Dict) -> Dict:
        """Run reviewer to QA content."""
        agent = self._get_agent("reviewer")
        return agent.review(content=content)
    
    def run_publisher(self, approved_content: Dict) -> Dict:
        """Run publisher to post content."""
        agent = self._get_agent("publisher")
        return agent.publish(content=approved_content, auto=self.config.auto_publish)
    
    def run_analyst(self, published_content: Dict) -> Dict:
        """Run analyst to measure performance."""
        agent = self._get_agent("analyst")
        return agent.analyze(published=published_content)
    
    def run_autonomous_cycle(self) -> Dict:
        """Run one complete autonomous cycle."""
        sf = self._get_socialflow()
        return sf.run_autonomous_cycle()
    
    def schedule_autonomous(self, interval_hours: int = 4) -> Dict:
        """Schedule autonomous runs."""
        sf = self._get_socialflow()
        return sf.schedule_autonomous(interval_hours=interval_hours)
    
    def add_account(self, platform: str, credentials: Dict) -> bool:
        """Add a social media account."""
        if not self.config.multi_account:
            return False
        
        if self.config.accounts is None:
            self.config.accounts = {}
        
        self.config.accounts[platform] = credentials
        return True
    
    def get_pipeline_status(self) -> Dict:
        """Get current pipeline status."""
        sf = self._get_socialflow()
        return sf.get_status()
    
    def get_analytics(self, days: int = 30) -> Dict:
        """Get performance analytics."""
        sf = self._get_socialflow()
        return sf.get_analytics(days=days)


if __name__ == "__main__":
    adapter = SocialFlowAdapter()
    
    print("SocialFlow Adapter initialized")
    print(f"Platforms: {adapter.config.platforms}")
    print(f"News sources: {adapter.config.news_sources}")
    
    # Test scout
    print("\nRunning scout...")
    result = adapter.run_scout()
    print(f"Scout found: {len(result.get('opportunities', []))} opportunities")