#!/usr/bin/env python3
"""
AgentOS Adapter — Integrates AgentOS's agent operating system.

AgentOS features:
- Agent runtime with persistence
- Multi-agent coordination
- Tool calling and function calling
- Memory management
- Workflow orchestration
- MCP server integration
- Local-first with cloud fallback
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent / "agentos"))

try:
    from agentos import AgentOS, Agent, Workflow, Memory, Tool
    AGENTOS_AVAILABLE = True
except ImportError:
    AGENTOS_AVAILABLE = False


class AgentOSAdapter:
    """
    Adapter for AgentOS — agent operating system.
    
    Features:
    - Agent runtime with persistence
    - Multi-agent coordination
    - Tool calling and function calling
    - Memory management
    - Workflow orchestration
    - MCP server integration
    - Local-first with cloud fallback
    """
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or {}
        self.agentos = None
        self._agents: Dict[str, Any] = {}
        self._workflows: Dict[str, Any] = {}
        self._memory_store = None
    
    def _get_agentos(self):
        if not AGENTOS_AVAILABLE:
            raise RuntimeError("AgentOS not available. Install from integrations/agentos")
        if self.agentos is None:
            self.agentos = AgentOS()
        return self.agentos
    
    def create_agent(self, name: str, role: str, capabilities: List[str] = None,
                     tools: List[str] = None, memory: bool = True) -> Dict:
        """Create a new agent."""
        agentos = self._get_agentos()
        agent = agentos.create_agent(
            name=name,
            role=role,
            capabilities=capabilities or [],
            tools=tools or [],
            memory=memory,
        )
        self._agents[name] = agent
        return agent.to_dict()
    
    def create_workflow(self, name: str, steps: List[Dict], agents: List[str] = None) -> Dict:
        """Create a multi-agent workflow."""
        agentos = self._get_agentos()
        workflow = agentos.create_workflow(
            name=name,
            steps=steps,
            agents=agents or [],
        )
        self._workflows[name] = workflow
        return workflow.to_dict()
    
    def run_workflow(self, workflow_name: str, input_data: Dict) -> Dict:
        """Execute a workflow."""
        if workflow_name not in self._workflows:
            raise ValueError(f"Workflow not found: {workflow_name}")
        
        workflow = self._workflows[workflow_name]
        result = workflow.execute(input_data)
        return result.to_dict()
    
    def create_agent_team(self, name: str, agents: List[str], coordinator: str = None) -> Dict:
        """Create a team of agents that work together."""
        agentos = self._get_agentos()
        team = agentos.create_team(
            name=name,
            agents=agents,
            coordinator=coordinator,
        )
        return team.to_dict()
    
    def run_agent(self, agent_name: str, task: str, context: Dict = None) -> Dict:
        """Run a single agent on a task."""
        if agent_name not in self._agents:
            raise ValueError(f"Agent not found: {agent_name}")
        
        agent = self._agents[agent_name]
        result = agent.run(task=task, context=context)
        return result.to_dict()
    
    def persist_memory(self, agent_name: str, memory_data: Dict) -> bool:
        """Persist agent memory."""
        if agent_name not in self._agents:
            return False
        
        agent = self._agents[agent_name]
        agent.memory.save(memory_data)
        return True
    
    def get_agent_memory(self, agent_name: str) -> Dict:
        """Get agent memory."""
        if agent_name not in self._agents:
            return {}
        
        agent = self._agents[agent_name]
        return agent.memory.load()
    
    def get_system_status(self) -> Dict:
        return {
            "agents": len(self._agents),
            "workflows": len(self._workflows),
            "status": "operational",
        }


if __name__ == "__main__":
    adapter = AgentOSAdapter()
    
    print("AgentOS Adapter initialized")
    
    # Create test agent
    agent = adapter.create_agent(
        name="researcher",
        role="Research Agent",
        capabilities=["web_search", "analysis", "summarization"],
        tools=["web_search", "browser", "summarizer"],
    )
    print(f"Created agent: {agent}")