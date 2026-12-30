# Integration Patterns — UNIFIED-CONCEPT-REPO

## Overview
Defines how components from 8 source repositories communicate, share state, and extend each other without breaking backward compatibility.

---

## 1. Adapter Pattern (Primary)

Every source repo gets an **Adapter** translating its native interface → unified interface.

```python
# Pattern: Adapter per repo
class RepoAdapter:
    def __init__(self, repo_path: Path):
        self.repo_path = repo_path
        self.native = self._load_native()
    
    def to_unified(self) -> UnifiedInterface:
        raise NotImplementedError
    
    def from_unified(self, unified: UnifiedInterface) -> NativeInterface:
        raise NotImplementedError
```

**Adapters Required:**
- `roles/role_book_adapter.py` — Role-Book → unified roles
- `intelligence/viralmind_adapter.py` — ViralMind v2 → unified intelligence
- `registry/viralmind_registry_adapter.py` — Registry → unified capabilities
- `motion/bang_motion_adapter.py` — Bang Motion → unified motion
- `blog/claude_adapter.py` — Claude Blog → unified content
- `blog/codex_adapter.py` — Codex Blog → unified content + CLI
- `mcp/unified_mcp_adapter.py` — 3 MCPs → unified MCP

---

## 2. Capability-Based Integration (Core)

**Registry is the single source of truth.** All layers register capabilities; others discover via registry.

```yaml
# Capability schema (registry/schema.py)
capability:
  id: "viral-blog-post"
  version: "1.0"
  layer: "features"
  dependencies:
    - intelligence.viral_scorer
    - intelligence.trend_researcher
    - content.blog_claude
    - content.blog_codex
    - registry.capability_mapper
  provides:
    - viral_blog_pipeline
    - viral_score_prediction
    - platform_optimization
  interfaces:
    cli: "viral-blog"
    api: "POST /viral-blog"
    mcp: "viral_blog_posts"
```

**Discovery Protocol:**
1. Layer registers capabilities at startup
2. Registry validates dependencies
3. Consumers query registry for capabilities
3. Runtime wiring via capability IDs

---

## 3. Event Bus (Cross-Layer Communication)

**Unified Event Bus** (Foundation layer) — all cross-layer communication via events.

```python
# Event types
class UnifiedEvent:
    CAPABILITY_REGISTERED = "capability.registered"
    CAPABILITY_UPDATED = "capability.updated"
    CONTENT_CREATED = "content.created"
    MOTION_GENERATED = "motion.generated"
    VIRAL_SCORED = "viral.scored"
    TREND_DETECTED = "trend.detected"
    PERSONA_LOADED = "persona.loaded"
    CONTENT_PUBLISHED = "content.published"
    VIRAL_OPTIMIZED = "viral.optimized"
    FACTORY_STEP_COMPLETE = "factory.step.complete"
```

**Publish/Subscribe:**
- Producers emit events (fire-and-forget)
- Consumers subscribe to relevant events
- Event bus handles delivery, retries, ordering
- Dead letter queue for failed deliveries

---

## 4. Unified Configuration

Single `unified-config.yaml` at root, layered overrides:

```yaml
# Base config (core/unified-config.yaml)
unified:
  version: "1.0.0-beta"
  defaults:
    provider: "gemini"
    viral_threshold: 0.75
    auto_publish: false
    dry_run: true

# Layer overrides (layer/config.yaml)
intelligence:
  defaults:
    provider: "gemini"
    viral_threshold: 0.80
    local_engine: true

features.viral_blog:
  defaults:
    auto_trend_alignment: true
    psychological_hooks: true
    platform_optimization: true

# Environment overrides (highest priority)
# UNIFIED_PROVIDER=openai UNIFIED_VIRAL_THRESHOLD=0.85
```

**Loading Priority:** Base → Layer → Environment → CLI args

---

## 5. Plugin Registry (Extensibility)

**Plugin Registry** (Foundation layer) — hot-pluggable extensions.

```python
# Plugin interface
class UnifiedPlugin:
    name: str
    version: str
    capabilities: List[str]  # capability IDs this plugin provides
    dependencies: List[str]  # capability IDs required
    
    def initialize(self, unified_context: UnifiedContext) -> None:
        pass
    
    def shutdown(self) -> None:
        pass
```

**Plugin Types:**
- `scorer` — new viral scoring algorithms
- `generator` — new motion/content generators
- `publisher` — new platform publishers
- `scorer` — new viral scoring algorithms
- `analyzer` — new content analyzers
- `provider` — new LLM providers
- `motion_generator` — new animation types

---

## 5. Backward Compatibility Contract

**ZERO DELETIONS** — guaranteed by:

1. **Copy-on-Integrate**: Source repos copied to `/layer/repo-name/` preserved exactly
2. **Adapter Layer**: All integration via adapters, never direct modification
2. **Legacy CLI Preserved**: Original CLIs remain functional at `/layer/repo-name/`
3. **Skill/Agent Preservation**: All skills, agents, scripts copied exactly
4. **MCP Servers Preserved**: Original MCP servers run unchanged
5. **Config Isolation**: Source configs never modified; unified config separate
5. **Data Isolation**: Source data directories never touched

**Migration Path:**
```
Legacy Repo → /layer/repo-name/ (exact copy)
      ↓
Adapter (/layer/adapter.py) → Unified Interface
      ↓
Unified Layer → Unified CLI/API/MCP
      ↓
Native Unified Components (future)
```

---

## 6. Cross-Repo Import Rules

| From Layer | Can Import From | Cannot Import From |
|------------|-----------------|-------------------|
| Foundation | — | All |
| Registry | Foundation | Intelligence, Content, Motion, Roles, Features |
| Intelligence | Foundation, Registry | Content, Motion, Roles, Features |
| Content | Foundation, Registry, Intelligence | Motion, Roles, Features |
| Motion | Foundation, Registry, Intelligence | Content, Roles, Features |
| Roles | Foundation, Registry | Intelligence, Content, Motion, Features |
| Features | All lower layers | Other features (unless declared) |
| Orchestration | All layers | Studio |
| Studio | All layers | — |

**Enforcement:** Static analysis in CI (`scripts/validate_imports.py`)

---

## 7. Data Flow Patterns

### Pull (Query) Pattern
```python
# Consumer pulls from provider
capabilities = registry.query(capability_ids=["viral-blog-post"])
viral_score = intelligence.viral_scorer.score(content)
```

### Push (Event) Pattern
```python
# Producer emits event
event_bus.emit(UnifiedEvent.CONTENT_CREATED, {
    "content_id": "abc123",
    "type": "blog_post",
    "platforms": ["blog", "linkedin", "twitter"]
})
# Consumers react
# - viral_scorer: scores content
# - amplifier: generates platform variants
# - factory: schedules next steps
```

### Stream (Continuous) Pattern
```python
# Continuous data flow
async for trend in intelligence.trend_researcher.stream():
    features.viral_blog.align_to_trend(trend)
    features.factory.replan_if_needed(trend)
```

---

## 8. Error Handling & Resilience

- **Circuit Breaker**: Per-capability circuit breakers
- **Retry Policy**: Exponential backoff with jitter
- **Fallback**: Graceful degradation (e.g., local engine if providers down)
- **Dead Letter Queue**: Failed events captured for replay
- **Health Checks**: Per-capability health endpoints
- **Graceful Degradation**: Features disable gracefully if deps unavailable

---

## 9. Testing Integration Contracts

**Contract Tests** per integration:
```python
# tests/contracts/test_registry_intelligence.py
def test_viral_scorer_registered():
    caps = registry.query(capability_ids=["viral_scorer"])
    assert len(caps) == 1
    assert caps[0].provides == ["viral_score", "psychology_hooks"]

def test_viral_scorer_dependency_satisfied():
    scorer = registry.get("viral_scorer")
    deps = registry.resolve_dependencies(scorer)
    assert all(d.is_available() for d in deps)
```

---

## 10. Observability

- **Structured Logging**: JSON logs with correlation IDs
- **Metrics**: Prometheus metrics per capability
- **Tracing**: Distributed tracing via correlation IDs
- **Alerting**: Health check failures → alerts
- **Audit Log**: All capability registrations, config changes, publishes

---

## Summary

| Pattern | Purpose | Used By |
|---------|---------|---------|
| Adapter | Legacy → Unified | All 7 integrations |
| Capability Registry | Single source of truth | All layers |
| Event Bus | Async cross-layer comms | All layers |
| Unified Config | Single config source | All layers |
| Plugin Registry | Extensibility | All layers |
| Compatibility Contract | Zero deletions guarantee | All integrations |
| Import Rules | Architecture enforcement | CI/CD |
| Data Flow Patterns | Sync/async patterns | All layers |
| Resilience | Production readiness | All capabilities |
| Contract Tests | Integration verification | CI/CD |