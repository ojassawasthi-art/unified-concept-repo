#!/usr/bin/env python3
"""
Role-Book MCP Bridge — Adapts Role-Book's read-only MCP server to unified MCP interface.

Provides unified MCP tools for role/persona queries while preserving the original
Role-Book MCP server exactly as-is.
"""

from __future__ import annotations

import asyncio
import json
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

# Add persona_loader to path
sys.path.insert(0, str(Path(__file__).parent))
from persona_loader import PersonaLoader, Persona  # noqa: E402


class RoleBookMCPBridge:
    """Bridges Role-Book's read-only MCP to unified MCP interface."""
    
    def __init__(self, role_book_path: Optional[Path] = None):
        if role_book_path is None:
            role_book_path = Path(__file__).parent.parent / "roles" / "role-book"
        self.role_book_path = role_book_path
        self.persona_loader = PersonaLoader()
        self.persona_loader.load()
        self._mcp_process: Optional[subprocess.Popen] = None
    
    def get_unified_tools(self) -> List[Dict]:
        """Return unified MCP tool definitions for Role-Book capabilities."""
        return [
            {
                "name": "roles.list",
                "description": "List all available roles/personas",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "domain": {"type": "string", "description": "Filter by domain (technology, marketing, etc.)"},
                        "include_psychology": {"type": "boolean", "default": False}
                    }
                }
            },
            {
                "name": "roles.get",
                "description": "Get detailed persona by ID",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "persona_id": {"type": "string", "description": "Persona ID (e.g., tech-cto)"},
                        "include_viral_profile": {"type": "boolean", "default": True}
                    },
                    "required": ["persona_id"]
                }
            },
            {
                "name": "roles.search",
                "description": "Search personas by capability, domain, or keyword",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "capability": {"type": "string"},
                        "domain": {"type": "string"},
                        "keyword": {"type": "string"},
                        "motion_style": {"type": "string", "enum": ["opener", "explainer", "stage_cartoon"]},
                        "blog_workflow": {"type": "string", "enum": [
                            "thought-leadership", "technical-deep-dive", "case-study", 
                            "tactical-guide", "trend-piece", "strategy-piece"
                        ]}
                    }
                }
            },
            {
                "name": "roles.get_viral_profile",
                "description": "Get viral optimization profile for a persona",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "persona_id": {"type": "string"},
                        "platform": {"type": "string", "enum": ["linkedin", "twitter", "blog", "youtube", "tiktok"]}
                    },
                    "required": ["persona_id"]
                }
            },
            {
                "name": "roles.get_for_motion",
                "description": "Get personas suited for a motion graphics style",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "motion_style": {"type": "string", "enum": ["opener", "explainer", "stage_cartoon"]}
                    },
                    "required": ["motion_style"]
                }
            },
            {
                "name": "roles.get_for_blog",
                "description": "Get personas suited for a blog workflow",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "workflow": {"type": "string", "enum": [
                            "thought-leadership", "technical-deep-dive", "case-study",
                            "tactical-guide", "trend-piece", "strategy-piece"
                        ]}
                    },
                    "required": ["workflow"]
                }
            },
        ]
    
    async def call_tool(self, name: str, arguments: Dict) -> Dict:
        """Execute a unified MCP tool call."""
        try:
            if name == "roles.list":
                return await self._list_roles(arguments)
            elif name == "roles.get":
                return await self._get_role(arguments)
            elif name == "roles.search":
                return await self._search_roles(arguments)
            elif name == "roles.get_viral_profile":
                return await self._get_viral_profile(arguments)
            elif name == "roles.get_for_motion":
                return await self._get_for_motion(arguments)
            elif name == "roles.get_for_blog":
                return await self._get_for_blog(arguments)
            else:
                return {"error": f"Unknown tool: {name}"}
        except Exception as e:
            return {"error": str(e)}
    
    async def _list_roles(self, args: Dict) -> Dict:
        domain = args.get("domain")
        include_psychology = args.get("include_psychology", False)
        
        personas = self.persona_loader._personas.values()
        if domain:
            personas = [p for p in personas if p.domain == domain]
        
        result = []
        for p in personas:
            item = {
                "id": p.id,
                "name": p.name,
                "domain": p.domain,
                "subdomain": p.subdomain,
                "archetype": p.viralmind_tags.archetype,
                "capabilities": p.capabilities,
            }
            if include_psychology:
                item["psychology"] = {
                    "traits": p.psychology.traits,
                    "triggers": p.psychology.triggers,
                    "platform_affinities": p.psychology.platform_affinities,
                }
            result.append(item)
        
        return {"roles": result, "count": len(result)}
    
    async def _get_role(self, args: Dict) -> Dict:
        persona_id = args["persona_id"]
        include_viral = args.get("include_viral_profile", True)
        
        persona = self.persona_loader.get(persona_id)
        if not persona:
            return {"error": f"Persona not found: {persona_id}"}
        
        result = {
            "id": persona.id,
            "name": persona.name,
            "domain": persona.domain,
            "subdomain": persona.subdomain,
            "capabilities": persona.capabilities,
            "viralmind_tags": {
                "primary": persona.viralmind_tags.primary,
                "secondary": persona.viralmind_tags.secondary,
                "archetype": persona.viralmind_tags.archetype,
            },
            "blog_workflows": [w.value for w in persona.blog_workflows],
            "motion_styles": [m.value for m in persona.motion_styles],
            "description": persona.description,
        }
        
        if include_viral:
            result["viral_profile"] = self.persona_loader.get_viral_profile(persona_id)
        
        return result
    
    async def _search_roles(self, args: Dict) -> Dict:
        capability = args.get("capability")
        domain = args.get("domain")
        keyword = args.get("keyword", "").lower()
        motion_style = args.get("motion_style")
        blog_workflow = args.get("blog_workflow")
        
        personas = list(self.persona_loader._personas.values())
        
        if capability:
            personas = [p for p in personas if capability in p.capabilities]
        if domain:
            personas = [p for p in personas if p.domain == domain]
        if keyword:
            personas = [p for p in personas if keyword in p.name.lower() or 
                       keyword in p.description.lower() or
                       any(keyword in c.lower() for c in p.capabilities)]
        if motion_style:
            from persona_loader import MotionStyle
            try:
                ms = MotionStyle(motion_style)
                personas = [p for p in personas if ms in p.motion_styles]
            except ValueError:
                pass
        if blog_workflow:
            from persona_loader import BlogWorkflow
            try:
                bw = BlogWorkflow(blog_workflow)
                personas = [p for p in personas if bw in p.blog_workflows]
            except ValueError:
                pass
        
        result = [{
            "id": p.id,
            "name": p.name,
            "domain": p.domain,
            "archetype": p.viralmind_tags.archetype,
        } for p in personas]
        
        return {"roles": result, "count": len(result)}
    
    async def _get_viral_profile(self, args: Dict) -> Dict:
        persona_id = args["persona_id"]
        platform = args.get("platform")
        
        profile = self.persona_loader.get_viral_profile(persona_id)
        if not profile:
            return {"error": f"Persona not found: {persona_id}"}
        
        if platform:
            affinity = profile["psychology"]["platform_affinities"].get(platform, 0)
            profile["platform_focus"] = {
                "platform": platform,
                "affinity": affinity,
                "recommended": affinity > 0.7
            }
        
        return profile
    
    async def _get_for_motion(self, args: Dict) -> Dict:
        from persona_loader import MotionStyle
        try:
            ms = MotionStyle(args["motion_style"])
        except ValueError:
            return {"error": f"Unknown motion style: {args['motion_style']}"}
        
        personas = self.persona_loader.get_for_motion(ms)
        return {
            "motion_style": args["motion_style"],
            "personas": [{
                "id": p.id,
                "name": p.name,
                "archetype": p.viralmind_tags.archetype,
                "domain": p.domain,
            } for p in personas],
            "count": len(personas)
        }
    
    async def _get_for_blog(self, args: Dict) -> Dict:
        from persona_loader import BlogWorkflow
        try:
            bw = BlogWorkflow(args["workflow"])
        except ValueError:
            return {"error": f"Unknown workflow: {args['workflow']}"}
        
        personas = self.persona_loader.get_for_blog_workflow(bw)
        return {
            "workflow": args["workflow"],
            "personas": [{
                "id": p.id,
                "name": p.name,
                "archetype": p.viralmind_tags.archetype,
                "domain": p.domain,
            } for p in personas],
            "count": len(personas)
        }
    
    # Legacy Role-Book MCP server management
    def start_legacy_mcp(self) -> bool:
        """Start the original Role-Book read-only MCP server."""
        mcp_script = self.role_book_path / "mcp_server.py"
        if not mcp_script.exists():
            return False
        
        try:
            self._mcp_process = subprocess.Popen(
                [sys.executable, str(mcp_script)],
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
            )
            return True
        except Exception:
            return False
    
    def stop_legacy_mcp(self) -> None:
        """Stop the legacy MCP server."""
        if self._mcp_process:
            self._mcp_process.terminate()
            self._mcp_process.wait(timeout=5)
            self._mcp_process = None
    
    def forward_to_legacy(self, request: Dict) -> Dict:
        """Forward request to legacy Role-Book MCP server."""
        if not self._mcp_process:
            if not self.start_legacy_mcp():
                return {"error": "Legacy MCP server not available"}
        
        try:
            request_json = json.dumps(request) + "\n"
            self._mcp_process.stdin.write(request_json.encode())
            self._mcp_process.stdin.flush()
            
            response_line = self._mcp_process.stdout.readline()
            return json.loads(response_line.decode())
        except Exception as e:
            return {"error": f"Legacy MCP communication failed: {e}"}


async def main():
    """Test the bridge."""
    bridge = RoleBookMCPBridge()
    
    print("=== Tools ===")
    tools = bridge.get_unified_tools()
    for t in tools:
        print(f"  {t['name']}: {t['description']}")
    
    print("\n=== List Roles ===")
    result = await bridge.call_tool("roles.list", {"include_psychology": True})
    print(f"Count: {result.get('count', 0)}")
    for r in result.get("roles", [])[:3]:
        print(f"  {r['id']}: {r['name']} ({r['archetype']})")
    
    print("\n=== Get Persona ===")
    result = await bridge.call_tool("roles.get", {"persona_id": "tech-cto", "include_viral_profile": True})
    print(f"Name: {result.get('name')}")
    print(f"Archetype: {result.get('viralmind_tags', {}).get('archetype')}")
    
    print("\n=== Viral Profile ===")
    result = await bridge.call_tool("roles.get_viral_profile", {"persona_id": "growth-marketer", "platform": "linkedin"})
    print(f"Platform affinity: {result.get('platform_focus', {}).get('affinity')}")


if __name__ == "__main__":
    asyncio.run(main())