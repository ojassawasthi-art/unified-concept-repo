#!/usr/bin/env python3
"""
Loopmark Agent Adapter — Integrates Loopmark's LangGraph marketing agent.

Loopmark features:
- Social content generation (Twitter, LinkedIn, Instagram, Facebook, Blog)
- Email campaigns and newsletters
- Audience research and lead funnel management
- Auto-posting to Twitter, LinkedIn, Buffer
- Complaint handling and customer support
- LangGraph-based agent orchestration
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent / "loopmark-agent"))

try:
    from loopmark import LoopmarkAgent, SocialAgent, EmailAgent, FunnelAgent, ComplaintAgent
    LOOPMARK_AVAILABLE = True
except ImportError:
    LOOPMARK_AVAILABLE = False


class Platform(Enum):
    TWITTER = "twitter"
    LINKEDIN = "linkedin"
    INSTAGRAM = "instagram"
    FACEBOOK = "facebook"
    BLOG = "blog"
    EMAIL = "email"
    BUFFER = "buffer"


class AgentType(Enum):
    POSTING = "posting"
    FUNNEL = "funnel"
    COMPLAINTS = "complaints"


@dataclass
class LoopmarkConfig:
    openai_api_key: str = ""
    auto_post: bool = False
    platforms: List[str] = None
    content_calendar: bool = True
    lead_funnel: bool = True
    
    def __post_init__(self):
        if self.platforms is None:
            self.platforms = ["twitter", "linkedin"]


class LoopmarkAdapter:
    """
    Adapter for Loopmark Agent — LangGraph marketing agent.
    
    Features:
    - Social content generation for 5 platforms
    - Email campaign generation
    - Audience research and lead funnel
    - Auto-posting to Twitter, LinkedIn, Buffer
    - Complaint handling
    - Content calendar management
    """
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or LoopmarkConfig()
        self.agent = None
        self._agents: Dict[AgentType, Any] = {}
    
    def _get_agent(self, agent_type: AgentType):
        if not LOOPMARK_AVAILABLE:
            raise RuntimeError("Loopmark not available. Install from integrations/loopmark-agent")
        
        if agent_type not in self._agents:
            if agent_type == AgentType.POSTING:
                from loopmark import SocialAgent
                self._agents[agent_type] = SocialAgent(api_key=self.config.openai_api_key)
            elif agent_type == AgentType.FUNNEL:
                from loopmark import FunnelAgent
                self._agents[agent_type] = FunnelAgent(api_key=self.config.openai_api_key)
            elif agent_type == AgentType.COMPLAINTS:
                from loopmark import ComplaintAgent
                self._agents[agent_type] = ComplaintAgent(api_key=self.config.openai_api_key)
        
        return self._agents[agent_type]
    
    def generate_social_content(self, topic: str, platforms: List[str] = None,
                                brand_voice: str = "", content_type: str = "post") -> Dict:
        """Generate social media content for multiple platforms."""
        agent = self._get_agent(AgentType.POSTING)
        platforms = platforms or self.config.platforms
        
        result = agent.generate_content(
            topic=topic,
            platforms=platforms,
            brand_voice=brand_voice,
            content_type=content_type,
        )
        
        return result
    
    def generate_email_campaign(self, topic: str, audience: str, 
                                campaign_type: str = "newsletter") -> Dict:
        """Generate email campaign."""
        from loopmark import EmailAgent
        agent = EmailAgent(api_key=self.config.openai_api_key)
        
        return agent.generate_campaign(
            topic=topic,
            audience=audience,
            campaign_type=campaign_type,
        )
    
    def research_audience(self, niche: str, platform: str = "linkedin") -> Dict:
        """Research audience for a niche."""
        agent = self._get_agent(AgentType.FUNNEL)
        
        return agent.research_audience(
            niche=niche,
            platform=platform,
        )
    
    def manage_lead_funnel(self, action: str, lead_data: Dict = None) -> Dict:
        """Manage lead funnel operations."""
        agent = self._get_agent(AgentType.FUNNEL)
        
        if action == "add_lead":
            return agent.add_lead(lead_data)
        elif action == "score_leads":
            return agent.score_leads()
        elif action == "nurture":
            return agent.nurture_sequence()
        elif action == "move_stage":
            return agent.move_stage(lead_data)
        elif action == "get_funnel":
            return agent.get_funnel_status()
        
        return {"error": f"Unknown action: {action}"}
    
    def handle_complaint(self, complaint_text: str, customer_info: Dict = None) -> Dict:
        """Handle customer complaint."""
        agent = self._get_agent(AgentType.COMPLAINTS)
        
        return agent.handle_complaint(
            complaint=complaint_text,
            customer_info=customer_info,
        )
    
    def auto_post(self, content: Dict, platforms: List[str] = None) -> Dict:
        """Auto-post content to platforms."""
        if not self.config.auto_post:
            return {"error": "Auto-post not enabled"}
        
        agent = self._get_agent(AgentType.POSTING)
        platforms = platforms or self.config.platforms
        
        return agent.auto_post(
            content=content,
            platforms=platforms,
        )
    
    def generate_content_calendar(self, niche: str, duration_days: int = 30) -> Dict:
        """Generate content calendar."""
        agent = self._get_agent(AgentType.POSTING)
        
        return agent.generate_calendar(
            niche=niche,
            duration_days=duration_days,
        )
    
    def get_agent_status(self) -> Dict:
        """Get status of all agents."""
        status = {}
        for agent_type in AgentType:
            try:
                agent = self._get_agent(agent_type)
                status[agent_type.value] = {"status": "ready", "type": agent_type.value}
            except Exception as e:
                status[agent_type.value] = {"status": "error", "error": str(e)}
        return status


if __name__ == "__main__":
    adapter = LoopmarkAdapter(LoopmarkConfig(openai_api_key="test", auto_post=False))
    
    print("Testing Loopmark Adapter...")
    status = adapter.get_agent_status()
    print(f"Agent status: {json.dumps(status, indent=2)}")