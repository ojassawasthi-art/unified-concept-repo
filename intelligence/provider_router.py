#!/usr/bin/env python3
"""
Provider Router — Unified multi-provider LLM routing.

Routes LLM calls to optimal provider (OpenAI, Anthropic, Gemini, Nemotron, Local)
with fallback, cost optimization, and capability matching.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, AsyncIterator
from dataclasses import dataclass
from enum import Enum
import sys
import asyncio
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from viralmind_adapter import ViralMindAdapter, Provider  # noqa: E402


class ModelCapability(Enum):
    REASONING = "reasoning"
    CREATIVE = "creative"
    CODING = "coding"
    ANALYSIS = "analysis"
    LONG_CONTEXT = "long_context"
    FAST = "fast"
    CHEAP = "cheap"
    LOCAL = "local"


@dataclass
class ModelSpec:
    """Model specification."""
    provider: Provider
    model: str
    capabilities: List[ModelCapability]
    max_tokens: int
    cost_per_1k_input: float
    cost_per_1k_output: float
    latency_ms: int
    supports_streaming: bool = True
    supports_functions: bool = False


@dataclass
class RoutingConfig:
    """Configuration for provider routing."""
    default_provider: Provider = Provider.GEMINI
    fallback_providers: List[Provider] = None
    prefer_local: bool = False
    cost_optimize: bool = True
    latency_optimize: bool = False
    capability_requirements: List[str] = None
    
    def __post_init__(self):
        if self.fallback_providers is None:
            self.fallback_providers = [
                Provider.GEMINI, Provider.OPENAI, Provider.ANTHROPIC, 
                Provider.NEMOTRON, Provider.LOCAL
            ]


# Model specifications (as of 2026)
MODEL_SPECS = {
    # OpenAI
    "gpt-5": ModelSpec(
        provider=Provider.OPENAI, model="gpt-5",
        capabilities=[ModelCapability.REASONING, ModelCapability.CODING, ModelCapability.ANALYSIS, ModelCapability.LONG_CONTEXT],
        max_tokens=128000, cost_per_1k_input=0.01, cost_per_1k_output=0.03, latency_ms=2000
    ),
    "gpt-4o": ModelSpec(
        provider=Provider.OPENAI, model="gpt-4o",
        capabilities=[ModelCapability.REASONING, ModelCapability.CODING, ModelCapability.ANALYSIS],
        max_tokens=128000, cost_per_1k_input=0.005, cost_per_1k_output=0.015, latency_ms=1500
    ),
    "gpt-4o-mini": ModelSpec(
        provider=Provider.OPENAI, model="gpt-4o-mini",
        capabilities=[ModelCapability.FAST, ModelCapability.CHEAP, ModelCapability.CODING],
        max_tokens=128000, cost_per_1k_input=0.00015, cost_per_1k_output=0.0006, latency_ms=800
    ),
    
    # Anthropic
    "claude-sonnet-4": ModelSpec(
        provider=Provider.ANTHROPIC, model="claude-sonnet-4-20250514",
        capabilities=[ModelCapability.REASONING, ModelCapability.CODING, ModelCapability.ANALYSIS, ModelCapability.LONG_CONTEXT],
        max_tokens=200000, cost_per_1k_input=0.003, cost_per_1k_output=0.015, latency_ms=1800
    ),
    "claude-haiku": ModelSpec(
        provider=Provider.ANTHROPIC, model="claude-3-5-haiku-20241022",
        capabilities=[ModelCapability.FAST, ModelCapability.CHEAP],
        max_tokens=200000, cost_per_1k_input=0.00025, cost_per_1k_output=0.00125, latency_ms=600
    ),
    
    # Google
    "gemini-2.5-pro": ModelSpec(
        provider=Provider.GEMINI, model="gemini-2.5-pro",
        capabilities=[ModelCapability.REASONING, ModelCapability.CODING, ModelCapability.ANALYSIS, ModelCapability.LONG_CONTEXT, ModelCapability.CREATIVE],
        max_tokens=2000000, cost_per_1k_input=0.00125, cost_per_1k_output=0.005, latency_ms=1200
    ),
    "gemini-2.5-flash": ModelSpec(
        provider=Provider.GEMINI, model="gemini-2.5-flash",
        capabilities=[ModelCapability.FAST, ModelCapability.CHEAP, ModelCapability.LONG_CONTEXT],
        max_tokens=1000000, cost_per_1k_input=0.000075, cost_per_1k_output=0.0003, latency_ms=500
    ),
    
    # Nemotron
    "nemotron-3-ultra": ModelSpec(
        provider=Provider.NEMOTRON, model="nvidia/nemotron-3-ultra-550b-a55b",
        capabilities=[ModelCapability.REASONING, ModelCapability.CODING, ModelCapability.ANALYSIS],
        max_tokens=128000, cost_per_1k_input=0.0, cost_per_1k_output=0.0, latency_ms=2500
    ),
    "nemotron-4-340b": ModelSpec(
        provider=Provider.NEMOTRON, model="nvidia/nemotron-4-340b-instruct",
        capabilities=[ModelCapability.REASONING, ModelCapability.CODING],
        max_tokens=128000, cost_per_1k_input=0.0, cost_per_1k_output=0.0, latency_ms=2000
    ),
    
    # Local
    "llama-3.1-70b": ModelSpec(
        provider=Provider.LOCAL, model="llama-3.1-70b-instruct",
        capabilities=[ModelCapability.LOCAL, ModelCapability.REASONING, ModelCapability.CODING, ModelCapability.LONG_CONTEXT],
        max_tokens=128000, cost_per_1k_input=0.0, cost_per_1k_output=0.0, latency_ms=5000
    ),
    "llama-3.1-8b": ModelSpec(
        provider=Provider.LOCAL, model="llama-3.1-8b-instruct",
        capabilities=[ModelCapability.LOCAL, ModelCapability.FAST, ModelCapability.CHEAP],
        max_tokens=128000, cost_per_1k_input=0.0, cost_per_1k_output=0.0, latency_ms=1000
    ),
}


class ProviderRouter:
    """
    Unified multi-provider LLM router with intelligent routing.
    
    Features:
    - Capability-based routing
    - Cost optimization
    - Latency optimization
    - Automatic fallback chain
    - Streaming support
    - Cost tracking
    - Capability matching
    """
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or {}
        self._adapter = None
        self._usage_stats: Dict[str, Dict] = {}
        self._model_cache: Dict[str, Any] = {}
    
    def _get_adapter(self):
        if not hasattr(self, '_adapter') or self._adapter is None:
            from viralmind_adapter import ViralMindAdapter
            self._adapter = ViralMindAdapter()
            if not self._adapter.is_available():
                self._adapter.initialize()
        return self._adapter
    
    def get_available_models(self) -> List[str]:
        """Get list of available model IDs."""
        return list(MODEL_SPECS.keys())
    
    def get_model_spec(self, model_id: str) -> Optional[ModelSpec]:
        return MODEL_SPECS.get(model_id)
    
    def list_models_by_capability(self, capability: str) -> List[str]:
        """List models supporting a capability."""
        cap = ModelCapability(capability)
        return [mid for mid, spec in MODEL_SPECS.items() if cap in spec.capabilities]
    
    def route(self, prompt: str, provider: Optional[str] = None, 
              model: Optional[str] = None, **kwargs) -> str:
        """Route LLM call to optimal provider."""
        adapter = self._get_adapter()
        provider_enum = Provider(provider) if provider else None
        return adapter.route_llm_call(prompt, provider=provider_enum, model=model, **kwargs)
    
    async def route_async(self, prompt: str, provider: Optional[str] = None,
                          model: Optional[str] = None, **kwargs) -> str:
        """Async route LLM call."""
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(None, self.route, prompt, provider, model, **kwargs)
    
    def stream(self, prompt: str, provider: Optional[str] = None, 
               model: Optional[str] = None, **kwargs) -> str:
        """Stream LLM response."""
        adapter = self._get_adapter()
        provider_enum = Provider(provider) if provider else None
        return adapter.stream_llm_call(prompt, provider=provider_enum, model=model, **kwargs)
    
    async def stream_async(self, prompt: str, provider: Optional[str] = None,
                           model: Optional[str] = None, **kwargs) -> AsyncIterator[str]:
        """Async stream LLM response."""
        loop = asyncio.get_event_loop()
        iterator = self.stream(prompt, provider, model, **kwargs)
        for chunk in iterator:
            yield chunk
            await asyncio.sleep(0)
    
    def select_optimal_model(self, requirements: Dict) -> Optional[str]:
        """
        Select optimal model based on requirements.
        
        Requirements keys:
        - capabilities: List[str] - required capabilities
        - max_cost_per_1k: float - max cost per 1k tokens
        - max_latency_ms: int - max acceptable latency
        - prefer_local: bool - prefer local models
        - min_context: int - minimum context window
        """
        candidates = []
        
        for model_id, spec in MODEL_SPECS.items():
            # Check capabilities
            required_caps = requirements.get("capabilities", [])
            if not all(ModelCapability(c) in spec.capabilities for c in required_caps):
                continue
            
            # Check cost
            max_cost = requirements.get("max_cost_per_1k", float('inf'))
            if spec.cost_per_1k_input > max_cost or spec.cost_per_1k_output > max_cost:
                continue
            
            # Check latency
            max_latency = requirements.get("max_latency_ms", float('inf'))
            if spec.latency_ms > max_latency:
                continue
            
            # Check context
            min_context = requirements.get("min_context", 0)
            if spec.max_tokens < min_context:
                continue
            
            # Check local preference
            if requirements.get("prefer_local") and spec.provider != Provider.LOCAL:
                continue
            
            candidates.append((model_id, spec))
        
        if not candidates:
            return None
        
        # Sort by optimization criteria
        optimize_for = requirements.get("optimize_for", "balanced")
        
        if optimize_for == "cost":
            candidates.sort(key=lambda x: x[1].cost_per_1k_input + x[1].cost_per_1k_output)
        elif optimize_for == "latency":
            candidates.sort(key=lambda x: x[1].latency_ms)
        elif optimize_for == "capability":
            candidates.sort(key=lambda x: len(x[1].capabilities), reverse=True)
        else:  # balanced
            candidates.sort(key=lambda x: (
                x[1].cost_per_1k_input + x[1].cost_per_1k_output,
                x[1].latency_ms
            ))
        
        return candidates[0][0] if candidates else None
    
    def route_with_fallback(self, prompt: str, requirements: Dict = None, **kwargs) -> str:
        """Route with automatic fallback chain."""
        if requirements:
            primary = self.select_optimal_model(requirements)
            if primary:
                try:
                    return self.route(prompt, model=primary, **kwargs)
                except Exception as e:
                    print(f"Primary model {primary} failed: {e}")
        
        # Fallback chain
        fallback_order = self.config.get("fallback_order", ["gemini-2.5-pro", "gpt-5", "claude-sonnet-4", "nemotron-3-ultra"])
        
        for model in fallback_order:
            try:
                return self.route(prompt, model=model, **kwargs)
            except Exception as e:
                print(f"Model {model} failed: {e}")
                continue
        
        raise RuntimeError("All models failed")
    
    def track_usage(self, model: str, input_tokens: int, output_tokens: int, cost: float):
        """Track usage statistics."""
        if model not in self._usage_stats:
            self._usage_stats[model] = {"input_tokens": 0, "output_tokens": 0, "cost": 0.0, "calls": 0}
        
        stats = self._usage_stats[model]
        stats["input_tokens"] += input_tokens
        stats["output_tokens"] += output_tokens
        stats["cost"] += cost
        stats["calls"] += 1
    
    def get_usage_report(self) -> Dict:
        return self._usage_stats.copy()
    
    def estimate_cost(self, model_id: str, input_tokens: int, output_tokens: int) -> float:
        """Estimate cost for model call."""
        spec = MODEL_SPECS.get(model_id)
        if not spec:
            return 0.0
        return (input_tokens / 1000) * spec.cost_per_1k_input + (output_tokens / 1000) * spec.cost_per_1k_output


# Convenience
_router_instance = None


def get_router(config: Optional[Dict] = None) -> ProviderRouter:
    global _router_instance
    if _router_instance is None:
        _router_instance = ProviderRouter(config)
    return _router_instance


def route(prompt: str, provider: str = None, model: str = None, **kwargs) -> str:
    return get_router().route(prompt, provider, model, **kwargs)


async def route_async(prompt: str, provider: str = None, model: str = None, **kwargs) -> str:
    return await get_router().route_async(prompt, provider, model, **kwargs)


def select_model(requirements: Dict) -> Optional[str]:
    return get_router().select_optimal_model(requirements)


if __name__ == "__main__":
    router = ProviderRouter()
    
    print("Available models:", len(router.get_available_models()))
    print("\nModels by capability 'reasoning':", router.list_models_by_capability("reasoning"))
    print("\nModels by capability 'local':", router.list_models_by_capability("local"))
    
    print("\nOptimal for reasoning + cheap:")
    optimal = router.select_optimal_model({
        "capabilities": ["reasoning"],
        "optimize_for": "cost"
    })
    print(f"  Selected: {optimal}")
    
    print("\nOptimal for local + reasoning:")
    optimal = router.select_optimal_model({
        "capabilities": ["reasoning"],
        "prefer_local": True
    })
    print(f"  Selected: {optimal}")