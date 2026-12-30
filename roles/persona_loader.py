#!/usr/bin/env python3
"""
Persona Loader — Loads Role-Book personas as ViralMind-compatible personas.

Provides unified interface for loading role definitions and converting them
to ViralMind-compatible persona objects with psychological profiles,
viral tags, content workflows, and motion style mappings.
"""

from __future__ import annotations

import yaml
from pathlib import Path
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any
from enum import Enum


class MotionStyle(Enum):
    OPENER = "opener"
    EXPLAINER = "explainer"
    STAGE_CARTOON = "stage_cartoon"


class BlogWorkflow(Enum):
    THOUGHT_LEADERSHIP = "thought-leadership"
    TECHNICAL_DEEP_DIVE = "technical-deep-dive"
    CASE_STUDY = "case-study"
    TACTICAL_GUIDE = "tactical-guide"
    TREND_PIECE = "trend-piece"
    STRATEGY_PIECE = "strategy-piece"
    LAUNCH_CASE_STUDY = "launch-case-study"
    TUTORIAL = "tutorial"


@dataclass
class ViralMindTags:
    """ViralMind psychological/viral tags for persona."""
    primary: List[str] = field(default_factory=list)
    secondary: List[str] = field(default_factory=list)
    archetype: str = ""


@dataclass
class PersonaPsychology:
    """Psychological profile for viral optimization."""
    traits: List[str] = field(default_factory=list)
    triggers: List[str] = field(default_factory=list)  # Psychological triggers
    content_preferences: Dict[str, float] = field(default_factory=dict)  # content_type -> affinity
    viral_hooks: List[str] = field(default_factory=list)  # Preferred hook types
    platform_affinities: Dict[str, float] = field(default_factory=dict)  # platform -> affinity


@dataclass
class Persona:
    """Unified persona representation combining Role-Book + ViralMind."""
    id: str
    name: str
    domain: str
    subdomain: str
    capabilities: List[str]
    viralmind_tags: ViralMindTags
    blog_workflows: List[BlogWorkflow]
    motion_styles: List[MotionStyle]
    psychology: PersonaPsychology
    description: str
    
    # Raw role data (preserved for compatibility)
    raw_role: Dict = field(default_factory=dict)


class PersonaLoader:
    """Loads and converts Role-Book roles to ViralMind-compatible personas."""
    
    def __init__(self, registry_path: Optional[Path] = None):
        if registry_path is None:
            registry_path = Path(__file__).parent / "registry.yaml"
        self.registry_path = registry_path
        self._personas: Dict[str, Persona] = {}
        self._loaded = False
    
    def load(self) -> Dict[str, Persona]:
        """Load all personas from registry.yaml."""
        if self._loaded:
            return self._personas
        
        with open(self.registry_path, 'r') as f:
            data = yaml.safe_load(f)
        
        roles = data.get('roles', [])
        for role_data in roles:
            persona = self._convert_role(role_data)
            self._personas[persona.id] = persona
        
        self._loaded = True
        return self._personas
    
    def _convert_role(self, role_data: Dict) -> Persona:
        """Convert raw role data to unified Persona."""
        # Parse viralmind tags
        tags_data = role_data.get('viralmind_tags', [])
        viralmind_tags = ViralMindTags(
            primary=tags_data[:3] if len(tags_data) >= 3 else tags_data,
            secondary=tags_data[3:] if len(tags_data) > 3 else [],
            archetype=self._infer_archetype(tags_data)
        )
        
        # Parse blog workflows
        blog_workflows = []
        for wf in role_data.get('blog_workflows', []):
            try:
                blog_workflows.append(BlogWorkflow(wf))
            except ValueError:
                pass  # Skip unknown workflows
        
        # Parse motion styles
        motion_styles = []
        for ms in role_data.get('motion_styles', []):
            try:
                motion_styles.append(MotionStyle(ms))
            except ValueError:
                pass
        
        # Build psychology profile
        psychology = self._build_psychology(role_data, viralmind_tags)
        
        return Persona(
            id=role_data['id'],
            name=role_data['name'],
            domain=role_data['domain'],
            subdomain=role_data.get('subdomain', ''),
            capabilities=role_data.get('capabilities', []),
            viralmind_tags=viralmind_tags,
            blog_workflows=blog_workflows,
            motion_styles=motion_styles,
            psychology=psychology,
            description=role_data.get('description', ''),
            raw_role=role_data
        )
    
    def _infer_archetype(self, tags: List[str]) -> str:
        """Infer psychological archetype from tags."""
        archetype_map = {
            'visionary': ['visionary', 'visionary-thinking', 'future-oriented'],
            'analytical': ['analytical', 'analytical-thinking', 'data-driven', 'evidence-based'],
            'strategic': ['strategic', 'strategic-thinking', 'long-term-thinking'],
            'creative': ['creative', 'innovative', 'visual-thinking'],
            'empathetic': ['empathetic', 'empathetic-thinking', 'user-centric', 'customer-centric'],
            'execution': ['execution-focused', 'results-driven', 'delivery-focused'],
            'leadership': ['leadership', 'coaching', 'people-first'],
            'technical': ['technical', 'technical-depth', 'technical-credible'],
            'growth': ['growth', 'growth-mindset', 'growth-focused'],
            'risk': ['risk-aware', 'risk-aware-thinking', 'adversarial-thinking'],
        }
        
        all_tags = ' '.join(tags).lower()
        for archetype, keywords in archetype_map.items():
            if any(kw in all_tags for kw in keywords):
                return archetype
        return "balanced"
    
    def _build_psychology(self, role_data: Dict, tags: ViralMindTags) -> PersonaPsychology:
        """Build psychological profile from role data and tags."""
        traits = role_data.get('viralmind_tags', [])
        primary_tags = tags.primary + tags.secondary
        
        # Map tags to psychological triggers
        trigger_map = {
            'authority': ['expertise', 'credentials', 'credentials-display'],
            'social_proof': ['testimonials', 'case-studies', 'user-counts'],
            'scarcity': ['limited-time', 'exclusive', 'early-access'],
            'reciprocity': ['free-value', 'templates', 'frameworks'],
            'commitment': ['consistency', 'pledge', 'public-commitment'],
            'liking': ['relatability', 'storytelling', 'vulnerability'],
            'unity': ['community', 'shared-identity', 'belonging'],
        }
        
        triggers = []
        for trigger, keywords in trigger_map.items():
            if any(kw in ' '.join(traits).lower() for kw in keywords):
                triggers.append(trigger)
        
        # Platform affinities from domain
        platform_affinities = {
            'linkedin': 0.9 if 'executive' in str(role_data.get('subdomain', '')).lower() else 0.6,
            'twitter': 0.8 if 'social' in str(role_data.get('domain', '')).lower() else 0.5,
            'blog': 0.8,
            'youtube': 0.6,
            'tiktok': 0.4,
        }
        
        # Content preferences
        content_preferences = {
            'deep_dive': 0.9 if 'technical' in ' '.join(traits).lower() else 0.5,
            'case_study': 0.8,
            'tutorial': 0.7,
            'trend_analysis': 0.8 if 'trend' in ' '.join(traits).lower() else 0.4,
            'framework': 0.8,
            'opinion': 0.6,
        }
        
        # Viral hooks
        viral_hooks = ['question', 'bold_claim', 'story', 'data', 'framework']
        
        return PersonaPsychology(
            traits=traits,
            triggers=triggers,
            content_preferences=content_preferences,
            viral_hooks=viral_hooks,
            platform_affinities=platform_affinities
        )
    
    def get(self, persona_id: str) -> Optional[Persona]:
        """Get persona by ID."""
        if not self._loaded:
            self.load()
        return self._personas.get(persona_id)
    
    def get_by_domain(self, domain: str) -> List[Persona]:
        """Get all personas in a domain."""
        if not self._loaded:
            self.load()
        return [p for p in self._personas.values() if p.domain == domain]
    
    def get_by_capability(self, capability: str) -> List[Persona]:
        """Get personas with a specific capability."""
        if not self._loaded:
            self.load()
        return [p for p in self._personas.values() if capability in p.capabilities]
    
    def get_for_motion(self, motion_style: MotionStyle) -> List[Persona]:
        """Get personas suited for a motion style."""
        if not self._loaded:
            self.load()
        return [p for p in self._personas.values() if motion_style in p.motion_styles]
    
    def get_for_blog_workflow(self, workflow: BlogWorkflow) -> List[Persona]:
        """Get personas suited for a blog workflow."""
        if not self._loaded:
            self.load()
        return [p for p in self._personas.values() if workflow in p.blog_workflows]
    
    def get_viral_profile(self, persona_id: str) -> Dict:
        """Get complete viral optimization profile for persona."""
        persona = self.get(persona_id)
        if not persona:
            return {}
        
        return {
            'id': persona.id,
            'name': persona.name,
            'archetype': persona.viralmind_tags.archetype,
            'primary_tags': persona.viralmind_tags.primary,
            'psychology': {
                'traits': persona.psychology.traits,
                'triggers': persona.psychology.triggers,
                'platform_affinities': persona.psychology.platform_affinities,
                'content_preferences': persona.psychology.content_preferences,
                'viral_hooks': persona.psychology.viral_hooks,
            },
            'recommended_workflows': [w.value for w in persona.blog_workflows],
            'recommended_motion_styles': [m.value for m in persona.motion_styles],
            'capabilities': persona.capabilities,
        }


def main():
    """CLI for testing persona loader."""
    import argparse
    import json
    
    parser = argparse.ArgumentParser(description="Persona Loader CLI")
    parser.add_argument("--list", action="store_true", help="List all personas")
    parser.add_argument("--get", help="Get persona by ID")
    parser.add_argument("--domain", help="Filter by domain")
    parser.add_argument("--motion", help="Filter by motion style")
    parser.add_argument("--workflow", help="Filter by blog workflow")
    parser.add_argument("--viral-profile", help="Get viral profile for persona")
    args = parser.parse_args()
    
    loader = PersonaLoader()
    loader.load()
    
    if args.list:
        for pid, p in loader._personas.items():
            print(f"{pid}: {p.name} ({p.domain}/{p.subdomain})")
    
    elif args.get:
        p = loader.get(args.get)
        if p:
            print(json.dumps({
                'id': p.id, 'name': p.name, 'domain': p.domain,
                'capabilities': p.capabilities,
                'archetype': p.viralmind_tags.archetype,
            }, indent=2))
        else:
            print(f"Persona not found: {args.get}")
    
    elif args.domain:
        for p in loader.get_by_domain(args.domain):
            print(f"{p.id}: {p.name}")
    
    elif args.motion:
        try:
            ms = MotionStyle(args.motion)
            for p in loader.get_for_motion(ms):
                print(f"{p.id}: {p.name}")
        except ValueError:
            print(f"Unknown motion style: {args.motion}")
    
    elif args.workflow:
        try:
            bw = BlogWorkflow(args.workflow)
            for p in loader.get_for_blog_workflow(bw):
                print(f"{p.id}: {p.name}")
        except ValueError:
            print(f"Unknown workflow: {args.workflow}")
    
    elif args.viral_profile:
        profile = loader.get_viral_profile(args.viral_profile)
        if profile:
            print(json.dumps(profile, indent=2))
        else:
            print(f"Persona not found: {args.viral_profile}")
    
    else:
        parser.print_help()


if __name__ == "__main__":
    main()