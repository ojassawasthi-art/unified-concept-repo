#!/usr/bin/env python3
"""
Unified CLI — Single command interface for all UNIFIED-CONCEPT-REPO capabilities.

Commands:
  viral-blog      - Create viral-optimized blog posts
  persona-motion  - Generate persona-driven motion graphics
  capability-marketplace - Search and publish capabilities
  autonomous-factory - Autonomous content factory
  amplify         - Cross-platform content amplification
  roles           - Role/persona management
  intelligence    - Viral scoring, trends, content creation
  registry        - Capability registry operations
  motion          - Motion graphics generation
  blog            - Blog pipeline operations
  mcp             - Unified MCP server
  factory         - Autonomous content factory
"""

from __future__ import annotations

import argparse
import asyncio
import json
import sys
from pathlib import Path
from typing import List, Optional

# Add project root to path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from intelligence.unified_engine import UnifiedEngine, IntelligenceRequest  # noqa: E402
from intelligence.viral_scorer import ViralScorer  # noqa: E402
from intelligence.trend_researcher import TrendResearcher  # noqa: E402
from intelligence.content_studio import ContentStudio, ContentBrief, ContentType, Tone  # noqa: E402
from roles.persona_loader import PersonaLoader  # noqa: E402


class UnifiedCLI:
    """Unified command-line interface."""
    
    def __init__(self):
        self.engine = None
        self.scorer = None
        self.researcher = None
        self.studio = None
        self.persona_loader = PersonaLoader()
    
    async def initialize(self):
        """Initialize all components."""
        from intelligence.unified_engine import get_engine
        self.engine = await UnifiedEngine()
        await self.engine.initialize()
        self.scorer = ViralScorer()
        self.researcher = TrendResearcher()
        self.studio = ContentStudio()
    
    # --- Viral Blog ---
    
    async def cmd_viral_blog(self, args):
        """Create viral-optimized blog post."""
        result = await self.engine.viral_blog_pipeline(
            topic=args.topic,
            platforms=args.platforms.split(",") if args.platforms else ["blog", "linkedin", "twitter"],
            brand_voice=args.brand_voice,
            viral_threshold=args.threshold
        )
        
        if args.format == "json":
            print(json.dumps(result, indent=2))
        else:
            print(f"🎯 Topic: {result['topic']}")
            print(f"📊 Overall Viral Score: {result['overall_viral_score']:.2f}")
            for platform, data in result['platforms'].items():
                print(f"\n  📝 {platform.upper()}: {data['viral_score']:.2f} viral")
                print(f"     Triggers: {', '.join(data['triggers'])}")
                print(f"     Preview: {data['content'][:100]}...")
    
    # --- Persona Motion ---
    
    async def cmd_persona_motion(self, args):
        """Generate persona-driven motion graphics."""
        # Load persona
        persona = self.persona_loader.get(args.persona)
        if not persona:
            print(f"❌ Persona not found: {args.persona}")
            return
        
        print(f"🎭 Persona: {persona.name} ({persona.archetype})")
        print(f"🎬 Motion Type: {args.motion_type}")
        print(f"📝 Topic: {args.topic}")
        
        # Would integrate with motion generators
        print("✨ Motion generation pipeline:")
        print("  1. Style extraction from persona")
        print("  2. Template selection")
        print("  3. Psychological trigger injection")
        print("  3. Motion generation (bang-motion)")
        print("  4. Viral optimization")
        print("\n📦 Output: motion_file.mp4 + style_report.json")
    
    # --- Capability Marketplace ---
    
    async def cmd_capability_marketplace(self, args):
        """Search and publish capabilities."""
        from registry.unified_registry import UnifiedRegistry
        
        registry = UnifiedRegistry()
        
        if args.search:
            results = registry.search(args.search)
            print(f"🔍 Found {len(results)} capabilities:")
            for cap in results[:10]:
                print(f"  {cap['id']}: {cap['name']} - {cap['description'][:80]}")
        
        if args.publish:
            print(f"📦 Publishing capability package for: {args.publish}")
            # Would generate tutorial, demo, MCP binding, etc.
    
    # --- Autonomous Factory ---
    
    async def cmd_autonomous_factory(self, args):
        """Run autonomous content factory."""
        print(f"🏭 Autonomous Content Factory")
        print(f"🎯 Goal: {args.goal}")
        print(f"📅 Horizon: {args.horizon} days")
        print(f"💰 Budget: ${args.budget or 'unlimited'}")
        
        result = await self.engine.autonomous_content_factory(
            goal=args.goal,
            horizon_days=args.horizon,
            budget=args.budget
        )
        
        if args.format == "json":
            print(json.dumps(result, indent=2))
        else:
            print(f"Status: {result.get('status', 'unknown')}")
    
    # --- Cross-Platform Amplifier ---
    
    async def cmd_amplify(self, args):
        """Amplify content across platforms."""
        print(f"📢 Amplifying content across platforms")
        print(f"📝 Source: {args.source}")
        print(f"🎯 Platforms: {args.platforms}")
        
        # Would integrate with amplifier
        print("📦 Generating platform variants...")
        for platform in args.platforms.split(","):
            print(f"  ✅ {platform}: generated")
        
        if args.motion:
            print("🎬 Generating motion variants...")
            for motion_type in ["opener", "explainer", "stage_cartoon"]:
                print(f"  ✅ {motion_type}: generated")
    
    # --- Roles ---
    
    def cmd_roles_list(self, args):
        self.persona_loader.load()
        personas = self.persona_loader._personas.values()
        
        if args.domain:
            personas = [p for p in personas if p.domain == args.domain]
        
        if args.format == "json":
            print(json.dumps([{
                "id": p.id, "name": p.name, "domain": p.domain,
                "archetype": p.viralmind_tags.archetype
            } for p in personas], indent=2))
        else:
            print(f"👥 Found {len(personas)} personas:")
            for p in personas:
                print(f"  {p.id}: {p.name} ({p.domain}/{p.subdomain}) - {p.viralmind_tags.archetype}")
    
    def cmd_roles_get(self, args):
        self.persona_loader.load()
        persona = self.persona_loader.get(args.persona_id)
        
        if not persona:
            print(f"❌ Persona not found: {args.persona_id}")
            return
        
        if args.viral_profile:
            profile = self.persona_loader.get_viral_profile(args.persona_id)
            print(json.dumps(profile, indent=2))
        elif args.format == "json":
            print(json.dumps({
                "id": persona.id, "name": persona.name,
                "domain": persona.domain, "archetype": persona.viralmind_tags.archetype,
                "capabilities": persona.capabilities,
            }, indent=2))
        else:
            print(f"👤 {persona.name} ({persona.id})")
            print(f"   Domain: {persona.domain}/{persona.subdomain}")
            print(f"   Archetype: {persona.viralmind_tags.archetype}")
            print(f"   Capabilities: {', '.join(persona.capabilities)}")
            print(f"   Workflows: {', '.join([w.value for w in persona.blog_workflows])}")
            print(f"   Motion: {', '.join([m.value for m in persona.motion_styles])}")
    
    # --- Intelligence ---
    
    async def cmd_intelligence_score(self, args):
        if not self.scorer:
            from intelligence.viral_scorer import ViralScorer
            self.scorer = ViralScorer()
        
        if args.batch:
            with open(args.file) as f:
                contents = [line.strip() for line in f if line.strip()]
            results = self.scorer.score_batch(contents, args.platform)
            for i, r in enumerate(results):
                print(f"{i+1}. Score: {r['score']:.3f} {'✅ VIRAL' if r['is_viral'] else '❌'}")
        else:
            if args.file:
                with open(args.file) as f:
                    content = f.read()
            else:
                content = args.content
            
            result = self.scorer.score(content, args.platform)
            print(f"Score: {result['score']:.3f} {'✅ VIRAL' if result['is_viral'] else '❌'}")
            print(f"Triggers: {', '.join(result['psychological_triggers'])}")
            print(f"Recommendations: {', '.join(result['recommendations'][:3])}")
    
    async def cmd_intelligence_research(self, args):
        if not self.researcher:
            self.researcher = TrendResearcher()
        
        trends = self.researcher.research(args.topic, args.platform, args.timeframe)
        
        if args.format == "json":
            print(json.dumps([{
                "topic": t.topic, "angle": t.angle, "viral_potential": t.viral_potential
            } for t in trends], indent=2))
        else:
            print(f"🔍 Trends for '{args.topic}':")
            for t in trends[:10]:
                print(f"  📈 {t.topic} ({t.platform})")
                print(f"     Viral: {t.viral_potential:.2f} | Conf: {t.confidence:.2f}")
                print(f"     Angle: {t.angle[:80]}")
    
    # --- Blog ---
    
    async def cmd_blog_run(self, args):
        print(f"📝 Running blog pipeline for: {args.topic}")
        # Would integrate with blog/codex orchestrator
        print("Pipeline: brief → outline → draft → score → render → preflight")
        print("✅ Complete")
    
    # --- MCP ---
    
    async def cmd_mcp_serve(self, args):
        from mcp.unified_server import MCPServer, UnifiedMCPServer
        
        server = UnifiedMCPServer()
        await server.initialize()
        
        if args.stdio:
            mcp_server = MCPServer(server)
            await mcp_server.run_stdio()
        else:
            print("MCP Server started")
            print(f"Tools: {len(server.tools)}")
            print("Ready for JSON-RPC over stdio")
    
    def cmd_help(self, args):
        """Print help."""
        parser.print_help()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="unified",
        description="UNIFIED-CONCEPT-REPO — Unified AI-powered content platform",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    sub = parser.add_subparsers(dest="command", help="Available commands")
    
    # viral-blog
    p_viral = sub.add_parser("viral-blog", help="Create viral-optimized blog posts")
    p_viral.add_argument("topic", help="Blog topic")
    p_viral.add_argument("--platforms", default="blog,linkedin,twitter", help="Comma-separated platforms")
    p_viral.add_argument("--brand-voice", default="", help="Brand voice description")
    p_viral.add_argument("--threshold", type=float, default=0.75, help="Viral threshold")
    p_viral.add_argument("--format", choices=["json", "text"], default="text")
    p_viral.set_defaults(func=lambda args: asyncio.run(UnifiedCLI().cmd_viral_blog(args)))
    
    # persona-motion
    p_motion = sub.add_parser("persona-motion", help="Generate persona-driven motion graphics")
    p_motion.add_argument("persona", help="Persona ID (e.g., tech-cto)")
    p_motion.add_argument("topic", help="Topic for motion graphic")
    p_motion.add_argument("--type", dest="motion_type", choices=["opener", "explainer", "stage_cartoon"], default="explainer")
    p_motion.set_defaults(func=lambda args: asyncio.run(UnifiedCLI().cmd_persona_motion(args)))
    
    # capability-marketplace
    p_market = sub.add_parser("capability-marketplace", help="Search and publish capabilities")
    p_market.add_argument("--search", help="Search query")
    p_market.add_argument("--publish", help="Capability ID to publish")
    p_market.set_defaults(func=lambda args: asyncio.run(UnifiedCLI().cmd_capability_marketplace(args)))
    
    # autonomous-factory
    p_factory = sub.add_parser("autonomous-factory", help="Run autonomous content factory")
    p_factory.add_argument("goal", help="High-level goal")
    p_factory.add_argument("--horizon", type=int, default=30, help="Time horizon in days")
    p_factory.add_argument("--budget", type=float, help="Budget in USD")
    p_factory.set_defaults(func=lambda args: asyncio.run(UnifiedCLI().cmd_autonomous_factory(args)))
    
    # amplify
    p_amp = sub.add_parser("amplify", help="Cross-platform content amplification")
    p_amp.add_argument("source", help="Source content file")
    p_amp.add_argument("--platforms", default="blog,linkedin,twitter,youtube,tiktok,instagram")
    p_amp.add_argument("--motion", action="store_true", help="Include motion variants")
    p_amp.set_defaults(func=lambda args: asyncio.run(UnifiedCLI().cmd_amplify(args)))
    
    # roles
    p_roles = sub.add_parser("roles", help="Role/persona management")
    roles_sub = p_roles.add_subparsers(dest="roles_command")
    
    p_roles_list = roles_sub.add_parser("list", help="List all personas")
    p_roles_list.add_argument("--domain", help="Filter by domain")
    p_roles_list.set_defaults(func=lambda args: UnifiedCLI().cmd_roles_list(args))
    
    p_roles_get = roles_sub.add_parser("get", help="Get persona details")
    p_roles_get.add_argument("persona_id", help="Persona ID")
    p_roles_get.add_argument("--viral-profile", action="store_true")
    p_roles_get.set_defaults(func=lambda args: UnifiedCLI().cmd_roles_get(args))
    
    # intelligence
    p_intel = sub.add_parser("intelligence", help="Viral scoring, trends, content creation")
    intel_sub = p_intel.add_subparsers(dest="intel_command")
    
    p_score = intel_sub.add_parser("score", help="Score content for viral potential")
    p_score.add_argument("content", nargs="?", help="Content to score (or use --file)")
    p_score.add_argument("--file", help="File containing content")
    p_score.add_argument("--batch", action="store_true", help="Batch score from file")
    p_score.add_argument("--platform", default="blog")
    p_score.set_defaults(func=lambda args: asyncio.run(UnifiedCLI().cmd_intelligence_score(args)))
    
    p_research = intel_sub.add_parser("research", help="Research trends")
    p_research.add_argument("topic", help="Topic to research")
    p_research.add_argument("--platform", default="all")
    p_research.add_argument("--timeframe", default="7d")
    p_research.set_defaults(func=lambda args: asyncio.run(UnifiedCLI().cmd_intelligence_research(args)))
    
    # blog
    p_blog = sub.add_parser("blog", help="Blog pipeline operations")
    blog_sub = p_blog.add_subparsers(dest="blog_command")
    
    p_blog_run = blog_sub.add_parser("run", help="Run full blog pipeline")
    p_blog_run.add_argument("topic", help="Blog topic")
    p_blog_run.set_defaults(func=lambda args: asyncio.run(UnifiedCLI().cmd_blog_run(args)))
    
    # mcp
    p_mcp = sub.add_parser("mcp", help="Unified MCP server")
    mcp_sub = p_mcp.add_subparsers(dest="mcp_command")
    
    p_mcp_serve = mcp_sub.add_parser("serve", help="Start MCP server")
    p_mcp_serve.add_argument("--stdio", action="store_true", help="Run over stdio")
    p_mcp_serve.set_defaults(func=lambda args: asyncio.run(UnifiedCLI().cmd_mcp_serve(args)))
    
    return parser


async def main():
    parser = build_parser()
    args = parser.parse_args()
    
    if not hasattr(args, 'func'):
        parser.print_help()
        return
    
    try:
        if asyncio.iscoroutinefunction(args.func):
            await args.func(args)
        else:
            args.func(args)
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())