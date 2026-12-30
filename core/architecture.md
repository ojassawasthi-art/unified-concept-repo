# UNIFIED-CONCEPT-REPO — Master Architecture

## Vision
A single, cohesive platform unifying **8 source repositories** into an autonomous AI-powered content creation, marketing, and intelligence engine.

## Source Repositories (All Preserved — Zero Deletions)

| Repo | Domain | Key Assets |
|------|--------|------------|
| **Role-Book** | Personas & Roles | 34 role guides, read-only MCP server |
| **viralmind-ai** | Basic README | — |
| **ViralMind-Marketing-** | Capability Registry | 705 capabilities, catalogue, validation, architecture |
| **viralmindAi** | Viral Scoring | SKILL.md, viral_scoring, score_content, branding, psychology |
| **ViralMindAi-v.2** | Intelligence Core | MCP, providers, content_studio, platform_intel, trend_research, router, local_engine, store, viral_scoring, psychology, branding_agency |
| **bang-motion** | Motion Graphics | SKILL, serve.py, kepala-ekspresi, openers, explainers, stage-cartoon, AE bridge, anti-PPT |
| **claude-blog** | Blog Pipeline (Claude) | 32 skills, 5 agents, 23 scripts, brain/, templates, references, .claude-plugin |
| **codex-blog** | Blog Pipeline (Codex) | CLI, orchestrator, MCP, publish, decay, 5 new skills, 23 scripts, brain |

---

## Unified Layered Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                        STUDIO LAYER (Unified CLI/UI)                │
│  unified-cli  │  unified-mcp  │  studio-dashboard  │  api-gateway  │
├─────────────────────────────────────────────────────────────────────┤
│                        ORCHESTRATION LAYER                          │
│  autonomous-factory  │  cross-platform-amplifier  │  viral-blog   │
│  persona-motion      │  capability-marketplace    │  amplify      │
├─────────────────────────────────────────────────────────────────────┤
│                        INTELLIGENCE LAYER                           │
│  viralmind-core (v2)  │  viral_scorer  │  trend_researcher        │
│  content_studio       │  provider_router  │  psychology_growth     │
├─────────────────────────────────────────────────────────────────────┤
│                        CONTENT LAYER                                │
│  claude-blog (32 skills, 5 agents)  │  codex-blog (CLI, MCP)      │
│  blog/claude/adapter  │  blog/codex/adapter  │  unified orchestrator │
├─────────────────────────────────────────────────────────────────────┤
│                        MOTION LAYER                                 │
│  bang-motion  │  generators (opener/explainer/stage)  │  AE bridge │
├─────────────────────────────────────────────────────────────────────┤
│                        ROLE LAYER                                   │
│  role-book (34 roles)  │  persona_loader  │  mcp_bridge           │
├─────────────────────────────────────────────────────────────────────┤
│                        REGISTRY LAYER                               │
│  viralmind-registry (705 caps)  │  capability_mapper  │  validator │
├─────────────────────────────────────────────────────────────────────┤
│                        MCP LAYER                                    │
│  unified_mcp_server  │  tool_registry  │  capability_discovery    │
│  auth  │  rate_limiter  │  load_balancer  │  health_monitor       │
├─────────────────────────────────────────────────────────────────────┤
│                        FOUNDATION LAYER                             │
│  unified-config  │  event-bus  │  plugin-registry  │  shared-utils │
└─────────────────────────────────────────────────────────────────────┘
```

---

## Data Flow Principles

1. **Unidirectional Flow**: Foundation → Registry → Intelligence → Content/Motion/Role → Orchestration → Studio
2. **Event-Driven**: All layers communicate via unified event bus
3. **Capability-Based**: Registry is the single source of truth for what's possible
3. **Persona-First**: Roles drive personalization across all layers
4. **Viral-Optimized**: Intelligence layer scores everything for virality
5. **Platform-Native**: Output adapts to each platform's format/algorithm

---

## Extension Points

- **Plugin Registry**: New skills, generators, scorers, publishers
- **Capability Registry**: New capabilities auto-discovered
- **Provider Router**: New LLM providers hot-pluggable
- **Motion Generators**: New animation types via generator interface
- **Publish Adapters**: New platforms via adapter pattern

---

## Backward Compatibility Guarantee

**ZERO DELETIONS** from source repos. All original structures preserved exactly:
- Each repo copied to its layer with `/legacy/` prefix option
- Adapters bridge legacy → unified interfaces
- Original CLIs, MCPs, skills, agents remain functional
- Migration path: legacy → adapter → unified → native

---

## 10+ Novel Features (Only Possible via Unification)

1. **Viral Blog Posts** — Blog + Viral Scoring + Trend Research + Platform Intel
2. **Persona-Driven Motion** — Roles + Bang Motion + Psychology
3. **Capability Marketplace** — Registry + MCP + Blog + Roles
4. **Autonomous Content Factory** — Orchestrator + Intelligence + Roles + Motion + Registry
5. **Cross-Platform Amplification** — Blog + Motion + Viral + Registry + MCP
6. **Persona-Driven Content Strategy** — Roles + Blog + Intelligence + Registry
7. **Viral Motion Graphics** — Motion + Viral Scoring + Trends + Psychology
8. **AI-Powered Capability Discovery** — Registry + Intelligence + Roles
9. **Automated Content Repurposing** — Blog + Motion + Amplifier + Registry
10. **Real-Time Viral Optimization Loop** — Intelligence + Blog + Motion + MCP + Analytics

---

## Directory Structure

```
UNIFIED-CONCEPT-REPO/
├── core/                    # Architecture, patterns, novel features
├── roles/                   # Role-Book integration
│   ├── role-book/           # Preserved exactly
│   ├── registry.yaml        # 34 roles indexed
│   ├── mcp_bridge.py        # MCP adapter
│   └── persona_loader.py    # ViralMind-compatible personas
├── intelligence/            # ViralMind core
│   ├── viralmind-core/      # Preserved exactly
│   ├── unified_engine.py    # Unified API
│   ├── viral_scorer.py      # Scoring + psychology
│   ├── trend_researcher.py  # Trends + platform intel
│   ├── content_studio.py    # Studio + branding
│   └── provider_router.py   # Multi-provider LLM
├── registry/                # Capability registry
│   ├── viralmind-registry/  # Preserved exactly
│   ├── unified_registry.py  # 705 caps loaded
│   ├── validator.py         # Cross-repo validation
│   ├── capability_mapper.py # Cross-layer mapping
│   ├── build_pipeline.py    # Unified builds
│   └── schema.py            # Unified schema
├── motion/                  # Bang Motion
│   ├── bang-motion/         # Preserved exactly
│   ├── unified_motion.py    # Unified API
│   ├── generators/          # Opener, explainer, stage
│   ├── ae_bridge.py         # After Effects
│   ├── anti_ppt.py          # PPT → motion
│   └── techniques_registry.py
├── blog/
│   ├── claude/              # Preserved exactly + adapter
│   └── codex/               # Preserved exactly + adapter + CLI bridge
├── mcp/                     # Unified MCP layer
│   ├── unified_server.py    # Aggregates 3 MCPs
│   ├── tool_registry.py     # Unified tool registry
│   ├── capability_discovery.py
│   ├── auth.py
│   ├── rate_limiter.py
│   ├── load_balancer.py
│   └── health_monitor.py
├── roles/                   # Role layer (duplicate for clarity)
├── features/                # 5 novel features
│   ├── viral_blog_posts.py
│   ├── persona_motion.py
│   ├── capability_marketplace.py
│   ├── autonomous_factory.py
│   └── cross_platform_amplifier.py
├── scripts/                 # Unified CLI entry points
├── studio/                  # Unified dashboard/UI
├── integrations/            # Cross-repo adapters
├── tests/                   # Unified test suite
├── docs/                    # Unified documentation
├── skills/                  # Unified skill registry
├── agents/                  # Unified agent registry
└── unified/                 # Unified entry points
```

---

## Configuration Schema (unified-config.yaml)

```yaml
unified:
  version: "1.0.0-beta"
  layers:
    foundation: {enabled: true}
    registry: {enabled: true, capabilities: 705}
    intelligence: {enabled: true, providers: [openai, anthropic, gemini, nemotron, local]}
    content: {enabled: true, claude: true, codex: true}
    motion: {enabled: true, generators: [opener, explainer, stage_cartoon]}
    roles: {enabled: true, count: 34}
    mcp: {enabled: true, servers: 3, aggregation: true}
    orchestration: {enabled: true, features: 5}
    studio: {enabled: true, cli: true, dashboard: true, api: true}
  defaults:
    provider: "gemini"
    viral_threshold: 0.75
    auto_publish: false
    dry_run: true
```

---

## Next: Implementation

All source repos cloned and preserved. Directory structure created. Next: populate each layer with copied sources + adapters + unified interfaces.