#!/usr/bin/env python3
"""
n8n Content Machine Adapter — Integrates n8n workflow automation for content.

Features:
- Visual workflow builder for content pipelines
- 400+ integrations
- Content scheduling and publishing
- Multi-platform distribution
- AI-powered content transformation
- Webhook and API triggers
- Workflow versioning
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent / "n8n-content-machine"))

try:
    from n8n_content import N8NContentMachine, Workflow, Node, Trigger
    N8N_AVAILABLE = True
except ImportError:
    N8N_AVAILABLE = False


class N8NContentAdapter:
    """
    Adapter for n8n Content Machine — visual workflow automation for content.
    
    Features:
    - Visual workflow builder for content pipelines
    - 400+ integrations (social, CMS, AI, storage, etc.)
    - Content scheduling and publishing
    - Multi-platform distribution
    - AI-powered content transformation
    - Webhook and API triggers
    - Workflow versioning and testing
    """
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or {}
        self.n8n = None
        self._workflows: Dict[str, Any] = {}
    
    def _get_n8n(self):
        if not N8N_AVAILABLE:
            raise RuntimeError("n8n Content Machine not available. Install from integrations/n8n-content-machine")
        if self.n8n is None:
            self.n8n = N8NContentMachine()
        return self.n8n
    
    def create_workflow(self, name: str, nodes: List[Dict], connections: List[Dict]) -> Dict:
        """Create a new n8n workflow."""
        n8n = self._get_n8n()
        workflow = n8n.create_workflow(
            name=name,
            nodes=nodes,
            connections=connections,
        )
        self._workflows[name] = workflow
        return workflow.to_dict()
    
    def create_content_pipeline(self, name: str, config: Dict) -> Dict:
        """Create a pre-built content pipeline workflow."""
        n8n = self._get_n8n()
        
        # Pre-built nodes for content pipeline
        nodes = [
            {
                "name": "Topic Trigger",
                "type": "n8n-nodes-base.webhook",
                "parameters": {"path": "content/new-topic"},
            },
            {
                "name": "Research Topic",
                "type": "n8n-nodes-base.httpRequest",
                "parameters": {
                    "url": "https://api.viralmind.ai/research",
                    "method": "POST",
                    "jsonParameters": True,
                    "options": {},
                },
            },
            {
                "name": "Generate Content",
                "type": "n8n-nodes-base.httpRequest",
                "parameters": {
                    "url": "https://api.viralmind.ai/create",
                    "method": "POST",
                    "jsonParameters": True,
                    "options": {},
                },
            },
            {
                "name": "Score Content",
                "type": "n8n-nodes-base.httpRequest",
                "parameters": {
                    "url": "https://api.viralmind.ai/score",
                    "method": "POST",
                    "jsonParameters": True,
                    "options": {},
                },
            },
            {
                "name": "Publish to Platforms",
                "type": "n8n-nodes-base.switch",
                "parameters": {
                    "rules": {
                        "value": "={{$json.platform}}",
                        "cases": [
                            {"value": "twitter", "output": 0},
                            {"value": "linkedin", "output": 1},
                            {"value": "blog", "output": 2},
                        ],
                    },
                },
            },
        ]
        
        connections = {
            "Topic Trigger": ["Research Topic"],
            "Research Topic": ["Generate Content"],
            "Generate Content": ["Score Content"],
            "Score Content": ["Publish to Platforms"],
        }
        
        workflow = self.create_workflow(name, nodes, connections)
        return workflow
    
    def create_social_distribution_workflow(self, name: str) -> Dict:
        """Create workflow for multi-platform social distribution."""
        nodes = [
            {"name": "Content Input", "type": "n8n-nodes-base.webhook"},
            {"name": "Transform for Twitter", "type": "n8n-nodes-base.function"},
            {"name": "Transform for LinkedIn", "type": "n8n-nodes-base.function"},
            {"name": "Transform for Instagram", "type": "n8n-nodes-base.function"},
            {"name": "Post to Twitter", "type": "n8n-nodes-base.twitter"},
            {"name": "Post to LinkedIn", "type": "n8n-nodes-base.linkedIn"},
            {"name": "Post to Instagram", "type": "n8n-nodes-base.instagram"},
        ]
        
        connections = {
            "Content Input": ["Transform for Twitter", "Transform for LinkedIn", "Transform for Instagram"],
            "Transform for Twitter": ["Post to Twitter"],
            "Transform for LinkedIn": ["Post to LinkedIn"],
            "Transform for Instagram": ["Post to Instagram"],
        }
        
        return self.create_workflow("Social Distribution", 
                                   [{"name": n["name"], "type": n["type"]} for n in nodes],
                                   [])
    
    def execute_workflow(self, workflow_name: str, input_data: Dict) -> Dict:
        """Execute a workflow with input data."""
        if workflow_name not in self._workflows:
            return {"error": "Workflow not found"}
        
        n8n = self._get_n8n()
        workflow = self._workflows[workflow_name]
        result = n8n.execute_workflow(workflow, input_data)
        return result.to_dict()
    
    def schedule_workflow(self, workflow_name: str, cron: str) -> bool:
        """Schedule workflow with cron expression."""
        if workflow_name not in self._workflows:
            return False
        
        n8n = self._get_n8n()
        return n8n.schedule_workflow(workflow_name, cron)
    
    def create_ai_content_node(self, prompt: str, model: str = "gpt-4") -> Dict:
        """Create an AI content generation node."""
        return {
            "name": "AI Content Generator",
            "type": "n8n-nodes-base.httpRequest",
            "parameters": {
                "url": "https://api.openai.com/v1/chat/completions",
                "method": "POST",
                "headers": {
                    "Authorization": "Bearer {{$credentials.openaiApiKey}}",
                    "Content-Type": "application/json",
                },
                "jsonParameters": True,
                "options": {},
                "bodyParametersJson": {
                    "model": model,
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0.7,
                    "max_tokens": 2000,
                },
            },
        }
    
    def create_publishing_nodes(self, platforms: List[str]) -> List[Dict]:
        """Create publishing nodes for platforms."""
        platform_nodes = {
            "twitter": {"type": "n8n-nodes-base.twitter", "resource": "tweet", "operation": "create"},
            "linkedin": {"type": "n8n-nodes-base.linkedIn", "resource": "post", "operation": "create"},
            "instagram": {"type": "n8n-nodes-base.instagram", "resource": "media", "operation": "create"},
            "facebook": {"type": "n8n-nodes-base.facebook", "resource": "pagePost", "operation": "create"},
            "youtube": {"type": "n8n-nodes-base.youtube", "resource": "video", "operation": "upload"},
            "blog": {"type": "n8n-nodes-base.wordpress", "resource": "post", "operation": "create"},
            "medium": {"type": "n8n-nodes-base.httpRequest", "url": "https://api.medium.com/v1/posts"},
        }
        
        nodes = []
        for platform in platforms:
            if platform in platform_nodes:
                node = platform_nodes[platform].copy()
                node["name"] = f"Publish to {platform.capitalize()}"
                nodes.append(node)
        
        return nodes
    
    def test_workflow(self, workflow_name: str, test_data: Dict) -> Dict:
        """Test workflow with sample data."""
        return self.execute_workflow(workflow_name, test_data)
    
    def get_workflow_status(self, workflow_name: str) -> Dict:
        """Get workflow execution status."""
        if workflow_name not in self._workflows:
            return {"error": "Workflow not found"}
        
        n8n = self._get_n8n()
        return n8n.get_workflow_status(workflow_name)


if __name__ == "__main__":
    adapter = N8NContentAdapter()
    
    print("n8n Content Machine Adapter initialized")
    
    # Create content pipeline
    pipeline = adapter.create_content_pipeline("Viral Content Pipeline", {})
    print(f"Created pipeline: {pipeline.get('name', 'Unknown')}")