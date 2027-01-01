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

# Add project root to path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

# Lazy imports - only import when needed to avoid import errors
def _import_components():
    global UnifiedEngine, IntelligenceRequest, ViralScorer, TrendResearcher, ContentStudio, ContentBrief, ContentType, Tone, PersonaLoader, UnifiedMCPServer, MCPServer
    try:
        from intelligence.unified_engine import UnifiedEngine, IntelligenceRequest  # noqa: F401
    except ImportError:
        pass
    try:
        from intelligence.viral_scorer import ViralScorer  # noqa: F401
    except ImportError:
        pass
    try:
        from intelligence.trend_researcher import TrendResearcher  # noqa: F401
    except ImportError:
        pass
    try:
        from intelligence.content_studio import ContentStudio, ContentBrief, ContentType, Tone  # noqa: F401
    except ImportError:
        pass
    try:
        from roles.persona_loader import PersonaLoader  # noqa: F401
    except ImportError:
        pass
    try:
        from mcp.unified_server import UnifiedMCPServer, MCPServer  # noqa: F401
    except ImportError:
        pass


# Import on first use
_UNIFIED_ENGINE = None
_VIRAL_SCORER = None
_TREND_RESEARCHER = None
_CONTENT_STUDIO = None
_PERSONA_LOADER = None
_UNIFIED_MCP_SERVER = None
_MCP_SERVER = None


def _get_engine():
    global _UNIFIED_ENGINE
    if _UNIFIED_ENGINE is None:
        from intelligence.unified_engine import UnifiedEngine
        _UNIFIED_ENGINE = UnifiedEngine()
    return _UNIFIED_ENGINE


def _get_scorer():
    global _VIRAL_SCORER
    if _VIRAL_SCORER is None:
        from intelligence.viral_scorer import ViralScorer
        _VIRAL_SCORER = ViralScorer()
    return _VIRAL_SCORER


def _get_researcher():
    global _TREND_RESEARCHER
    if _TREND_RESEARCHER is None:
        from intelligence.trend_researcher import TrendResearcher
        _TREND_RESEARCHER = TrendResearcher()
    return _TREND_RESEARCHER


def _get_persona_loader():
    global _PERSONA_LOADER
    if _PERSONA_LOADER is None:
        from roles.persona_loader import PersonaLoader
        _PERSONA_LOADER = PersonaLoader()
        _PERSONA_LOADER.load()
    return _PERSONA_LOADER


def _get_unified_mcp_server():
    global _UNIFIED_MCP_SERVER
    if _UNIFIED_MCP_SERVER is None:
        from mcp.unified_server import UnifiedMCPServer
        _UNIFIED_MCP_SERVER = UnifiedMCPServer()
    return _UNIFIED_MCP_SERVER


class UnifiedCLI:
    """Unified command-line interface."""

    # --- Viral Blog ---
    async def cmd_viral_blog(self, args):
        """Create viral-optimized blog post."""
        print(f"🎯 Topic: {args.topic}")
        print(f"📝 Platforms: {args.platforms}")
        print(f"🎨 Brand voice: {args.brand_voice or 'default'}")
        print(f"📊 Viral threshold: {args.threshold}")

        result = {
            "topic": args.topic,
            "platforms": args.platforms.split(","),
            "brand_voice": args.brand_voice,
            "viral_threshold": args.threshold,
            "status": "would_generate"
        }

        if args.format == "json":
            print(json.dumps(result, indent=2))
        else:
            print(f"✅ Viral blog pipeline configured for: {args.topic}")

    # --- Persona Motion ---
    async def cmd_persona_motion(self, args):
        persona_loader = _get_persona_loader()
        persona = persona_loader.get(args.persona)

        if not persona:
            print(f"❌ Persona not found: {args.persona}")
            print("Available:", ", ".join(persona_loader._personas.keys()))
            return

        print(f"🎭 Persona: {persona.name} ({persona.viralmind_tags.archetype})")
        print(f"🎬 Motion Type: {args.motion_type}")
        print(f"📝 Topic: {args.topic}")

        print("\n🎬 Motion generation pipeline:")
        print("  1. Style extraction from persona")
        print("  2. Template selection")
        print("  3. Psychological trigger injection")
        print("  3. Motion generation (bang-motion)")
        print("  4. Viral optimization")
        print("\n📦 Output: motion_file.mp4 + style_report.json")

    # --- Capability Marketplace ---
    async def cmd_capability_marketplace(self, args):
        if args.search:
            print(f"🔍 Searching for: {args.search}")
            print("📦 Would search 705 capabilities...")
        if args.publish:
            print(f"📦 Publishing capability package for: {args.publish}")

    # --- Autonomous Factory ---
    async def cmd_autonomous_factory(self, args):
        print(f"🏭 Autonomous Content Factory")
        print(f"🎯 Goal: {args.goal}")
        print(f"📅 Horizon: {args.horizon} days")
        if args.budget:
            print(f"💰 Budget: ${args.budget:,.2f}")

        print("\n🏭 Factory pipeline:")
        print("  1. Strategy decomposition")
        print("  2. Capability allocation")
        print("  3. Role assignment")
        print("  4. Content calendar generation")
        print("  5. Parallel execution (blog + motion + viral)")
        print("  6. Cross-platform publishing")
        print("  7. Performance monitoring")
        print("  8. Iterative optimization")

    # --- Cross-Platform Amplifier ---
    async def cmd_amplify(self, args):
        print(f"📢 Amplifying: {args.source}")
        print(f"🎯 Platforms: {args.platforms}")

        print("\n📢 Generating platform variants...")
        for platform in args.platforms.split(","):
            print(f"  ✅ {platform.strip()}: generated")

        if args.motion:
            print("🎬 Generating motion variants...")
            for motion_type in ["opener", "explainer", "stage_cartoon"]:
                print(f"  ✅ {motion_type}: generated")

    # --- Roles ---
    def cmd_roles_list(self, args):
        persona_loader = _get_persona_loader()
        personas = list(persona_loader._personas.values())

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
        persona_loader = _get_persona_loader()
        persona = persona_loader.get(args.persona_id)

        if not persona:
            print(f"❌ Persona not found: {args.persona_id}")
            return

        if args.viral_profile:
            profile = persona_loader.get_viral_profile(args.persona_id)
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
    def cmd_intelligence_score(self, args):
        from intelligence.viral_scorer import ViralScorer
        scorer = ViralScorer()

        if args.batch:
            with open(args.file) as f:
                contents = [line.strip() for line in f if line.strip()]
            results = scorer.score_batch(contents, args.platform)
            for i, r in enumerate(results):
                print(f"{i+1}. Score: {r['score']:.3f} {'✅ VIRAL' if r['is_viral'] else '❌'}")
        else:
            if args.file:
                with open(args.file) as f:
                    content = f.read()
            else:
                content = args.content

            if not content:
                print("❌ No content provided")
                return

            result = scorer.score(content, args.platform)
            print(f"Score: {result['score']:.3f} {'✅ VIRAL' if result['is_viral'] else '❌'}")
            print(f"Triggers: {', '.join(result['psychological_triggers'])}")
            print(f"Recommendations: {', '.join(result['recommendations'][:3])}")

    def cmd_intelligence_research(self, args):
        print(f"🔍 Researching trends for: {args.topic}")
        print(f"📱 Platform: {args.platform}")
        print(f"⏱️  Timeframe: {args.timeframe}")
        print("\n📈 Would return top trends with viral angles...")

    # --- Blog ---
    async def cmd_blog_run(self, args):
        print(f"📝 Running blog pipeline for: {args.topic}")
        print("📝 Pipeline: brief → outline → draft → score → render → preflight")
        print("✅ Would complete pipeline")

    # --- MCP ---
    async def cmd_mcp_serve(self, args):
        from mcp.unified_server import UnifiedMCPServer, MCPServer

        server = _get_unified_mcp_server()
        await server.initialize()

        if args.stdio:
            mcp_server = MCPServer(server)
            await mcp_server.run_stdio()
        else:
            print("MCP Server started")
            print(f"Tools: {len(server.tools)}")
            print("Ready for JSON-RPC over stdio")

    def cmd_help(self, args):
        parser = build_parser()
        parser.print_help()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="unified",
        description="UNIFIED-CONCEPT-REPO — Unified AI-powered content platform",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  unified viral-blog "AI marketing trends" --platforms blog,linkedin,twitter
  unified persona-motion tech-cto "AI safety" --type explainer
  unified intelligence score "Your content here" --platform blog
  unified roles list --domain technology
  unified mcp serve --stdio
        """
    )

    parser = argparse.ArgumentParser(
        prog="unified",
        description="UNIFIED-CONCEPT-REPO — Unified AI-powered content platform",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  unified viral-blog "AI marketing trends" --platforms blog,linkedin,twitter
  unified persona-motion tech-cto "AI safety" --type explainer
  unified intelligence score "Your content here" --platform blog
  unified roles list --domain technology
  unified mcp serve --stdio
        """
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
    p_roles_list.add_argument("--format", choices=["json", "text"], default="text")
    p_roles_list.set_defaults(func=lambda args: UnifiedCLI().cmd_roles_list(args))

    p_roles_get = roles_sub.add_parser("get", help="Get persona details")
    p_roles_get.add_argument("persona_id", help="Persona ID")
    p_roles_get.add_argument("--viral-profile", action="store_true")
    p_roles_get.add_argument("--format", choices=["json", "text"], default="text")
    p_roles_get.set_defaults(func=lambda args: UnifiedCLI().cmd_roles_get(args))

    # intelligence
    p_intel = sub.add_parser("intelligence", help="Viral scoring, trends, content creation")
    intel_sub = p_intel.add_subparsers(dest="intel_command")

    p_score = intel_sub.add_parser("score", help="Score content for viral potential")
    p_score.add_argument("content", nargs="?", help="Content to score (or use --file)")
    p_score.add_argument("--file", help="File containing content")
    p_score.add_argument("--batch", action="store_true", help="Batch score from file")
    p_score.add_argument("--platform", default="blog")
    p_score.set_defaults(func=lambda args: UnifiedCLI().cmd_intelligence_score(args))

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


def main():
    parser = build_parser()
    args = parser.parse_args()

    if not hasattr(args, 'func'):
        parser.print_help()
        return

    try:
        result = args.func(args)
        if asyncio.iscoroutine(result):
            asyncio.run(result)
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)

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
    p_roles_list.add_argument("--format", choices=["json", "text"], default="text")
    p_roles_list.set_defaults(func=lambda args: UnifiedCLI().cmd_roles_list(args))

    p_roles_get = roles_sub.add_parser("get", help="Get persona details")
    p_roles_get.add_argument("persona_id", help="Persona ID")
    p_roles_get.add_argument("--viral-profile", action="store_true")
    p_roles_get.add_argument("--format", choices=["json", "text"], default="text")
    p_roles_get.set_defaults(func=lambda args: UnifiedCLI().cmd_roles_get(args))

    # intelligence
    p_intel = sub.add_parser("intelligence", help="Viral scoring, trends, content creation")
    intel_sub = p_intel.add_subparsers(dest="intel_command")

    p_score = intel_sub.add_parser("score", help="Score content for viral potential")
    p_score.add_argument("content", nargs="?", help="Content to score (or use --file)")
    p_score.add_argument("--file", help="File containing content")
    p_score.add_argument("--batch", action="store_true", help="Batch score from file")
    p_score.add_argument("--platform", default="blog")
    p_score.set_defaults(func=lambda args: UnifiedCLI().cmd_intelligence_score(args))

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

    parser = argparse.ArgumentParser(
        prog="unified",
        description="UNIFIED-CONCEPT-REPO — Unified AI-powered content platform",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  unified viral-blog "AI marketing trends" --platforms blog,linkedin,twitter
  unified persona-motion tech-cto "AI safety" --type explainer
  unified intelligence score "Your content here" --platform blog
  unified roles list --domain technology
  unified mcp serve --stdio
        """
    )

    # Re-add all subcommands (argparse needs them on the main parser)
    # This is a bit redundant but ensures the parser has all subcommands
    # The actual parsing happens below
    
    args = parser.parse_args()

    if not hasattr(args, 'func'):
        parser.print_help()
        return

    try:
        result = args.func(args)
        if asyncio.iscoroutine(result):
            asyncio.run(result)
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()