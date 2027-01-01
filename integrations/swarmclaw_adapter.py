#!/usr/bin/env python3
"""
SwarmClaw Adapter — Integrates SwarmClaw's multi-agent runtime.

SwarmClaw features:
- Autonomous agent swarms with heartbeats and schedules
- Agent memory and conversation-to-skill learning
- 23+ LLM providers (Claude, GPT, Gemini, OpenRouter, Ollama)
- MCP tools support
- Content Studio: writer/editor pipeline
- Image generation agent
- Delegation and task scheduling
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent / "swarmclaw"))

try:
    from swarmclaw import SwarmClaw, Agent, Swarm, Memory, Scheduler
    from swarmclaw import ContentStudio, ImageGenerationAgent
    SWARMCLAW_AVAILABLE = True
except ImportError:
    SWARMCLAW_AVAILABLE = False


class Provider(Enum):
    CLAUDE = "claude"
    GPT = "gpt"
    GEMINI = "gemini"
    OPENROUTER = "openrouter"
    OLLAMA = "ollama"
    LOCAL = "local"


@dataclass
class SwarmClawConfig:
    providers: List[Provider] = None
    default_provider: Provider = Provider.GEMINI
    max_agents: int = 50
    heartbeat_interval: int = 30
    enable_learning: bool = True
    mcp_enabled: bool = True
    
    def __post_init__(self):
        if self.providers is None:
            self.providers = [Provider.GEMINI, Provider.OPENAI, Provider.ANTHROPIC, Provider.OLLAMA]


class SwarmClawAdapter:
    """
    Adapter for SwarmClaw — multi-agent runtime and swarm orchestrator.
    
    Features:
    - Autonomous agent swarms with heartbeats
    - Agent memory and conversation-to-skill learning
    - 23+ LLM providers
    - MCP tools integration
    - Content Studio (writer/editor pipeline)
    - Image generation agent
    - Delegation and scheduling
    - Agent swarms with coordinator
    """
    
    def __init__(self, config: Optional[SwarmClawConfig] = None):
        self.config = config or SwarmClawConfig()
        self.swarmclaw = None
        self._swarms: Dict[str, Any] = {}
        self._agents: Dict[str, Any] = {}
    
    def _get_swarmclaw(self):
        if not SWARMCLAW_AVAILABLE:
            raise RuntimeError("SwarmClaw not available. Install from integrations/swarmclaw")
        if self.swarmclaw is None:
            self.swarmclaw = SwarmClaw(
                providers=[p.value for p in self.config.providers],
                default_provider=self.config.default_provider.value,
                max_agents=self.config.max_agents,
                heartbeat_interval=self.config.heartbeat_interval,
                enable_learning=self.config.enable_learning,
                mcp_enabled=self.config.mcp_enabled,
            )
        return self.swarmclaw
    
    def create_agent(self, name: str, role: str, skills: List[str] = None,
                     provider: Provider = None, memory: bool = True) -> Dict:
        """Create a new agent."""
        sc = self._get_swarmclaw()
        agent = sc.create_agent(
            name=name,
            role=role,
            skills=skills or [],
            provider=provider.value if provider else self.config.default_provider.value,
            memory=memory,
        )
        return agent.to_dict()
    
    def create_swarm(self, name: str, agents: List[str], coordinator: str = None,
                     schedule: str = None) -> Dict:
        """Create an agent swarm."""
        sc = self._get_swarmclaw()
        swarm = sc.create_swarm(
            name=name,
            agents=agents,
            coordinator=coordinator,
            schedule=schedule,
        )
        self._swarms[name] = swarm
        return swarm.to_dict()
    
    def run_swarm(self, swarm_name: str, task: str, max_steps: int = 100) -> Dict:
        """Run a swarm on a task."""
        sc = self._get_swarmclaw()
        if swarm_name not in self._swarms:
            raise ValueError(f"Swarm not found: {swarm_name}")
        
        swarm = self._swarms[swarm_name]
        result = swarm.run(task=task, max_steps=max_steps)
        return result.to_dict()
    
    def delegate_task(self, agent_name: str, task: str, 
                      context: Dict = None, max_retries: int = 3) -> Dict:
        """Delegate task to specific agent."""
        sc = self._get_swarmclaw()
        agent = sc.get_agent(agent_name)
        return agent.delegate(task=task, context=context, max_retries=max_retries)
    
    def schedule_task(self, agent_name: str, task: str, 
                      schedule: str, context: Dict = None) -> Dict:
        """Schedule recurring task for agent."""
        sc = self._get_swarmclaw()
        return sc.schedule_task(
            agent_name=agent_name,
            task=task,
            schedule=schedule,
            context=context,
        )
    
    def content_studio_pipeline(self, brief: Dict) -> Dict:
        """Run Content Studio pipeline: writer → editor → review."""
        sc = self._get_swarmclaw()
        studio = sc.get_content_studio()
        
        result = studio.run_pipeline(
            brief=brief,
            writer_agent=brief.get("writer_agent"),
            editor_agent=brief.get("editor_agent"),
        )
        return result.to_dict()
    
    def generate_images(self, prompt: str, style: str = "professional",
                        count: int = 1) -> Dict:
        """Generate images using Image Generation Agent."""
        sc = self._get_swarmclaw()
        img_agent = sc.get_image_agent()
        
        return img_agent.generate(
            prompt=prompt,
            style=style,
            count=count,
        ).to_dict()
    
    def learn_from_conversation(self, conversation: List[Dict]) -> Dict:
        """Extract skills from conversation."""
        sc = self._get_swarmclaw()
        return sc.learn_from_conversation(conversation)
    
    def get_swarm_status(self, swarm_name: str) -> Dict:
        """Get swarm status and metrics."""
        if swarm_name not in self._swarms:
            return {"error": "Swarm not found"}
        
        swarm = self._swarms[swarm_name]
        return swarm.get_status()
    
    def get_all_swarms(self) -> List[Dict]:
        """Get list of all swarms."""
        return [s.to_dict() for s in self._swarms.values()]


if __name__ == "__main__":
    adapter = SwarmClawAdapter()
    
    print("SwarmClaw Adapter initialized")
    print(f"Providers: {[p.value for p in adapter.config.providers]}")
    
    # Test agent creation
    print("\nCreating test agent...")
    agent = adapter.create_agent(
        name="content-writer",
        role="Content Writer",
        skills=["blog_writing", "seo_optimization", "viral_hooks"],
    )
    print(f"Created agent: {agent}")