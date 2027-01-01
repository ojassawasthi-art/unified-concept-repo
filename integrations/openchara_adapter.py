#!/usr/bin/env python3
"""
OpenCharaAgent Adapter — Integrates OpenCharaAgent's character-driven AI agents.

Features:
- Character-driven AI agents with persistent personalities
- Long-term memory and relationship tracking
- Roleplay and narrative generation
- Multi-agent interactions
- Emotional modeling
- Persistent world state
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent / "opencharaagent"))

try:
    from openchara import OpenCharaAgent, Character, World, Memory, Relationship
    OPENCHARA_AVAILABLE = True
except ImportError:
    OPENCHARA_AVAILABLE = False


class OpenCharaAdapter:
    """
    Adapter for OpenCharaAgent — character-driven AI agents with persistent personalities.
    
    Features:
    - Character-driven AI agents with persistent personalities
    - Long-term memory and relationship tracking
    - Roleplay and narrative generation
    - Multi-agent interactions and dialogues
    - Emotional modeling and expression
    - Persistent world state
    - Character development arcs
    """
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or {}
        self.chara = None
        self._characters: Dict[str, Any] = {}
        self._worlds: Dict[str, Any] = {}
        self._relationships: Dict[str, Any] = {}
    
    def _get_chara(self):
        if not OPENCHARA_AVAILABLE:
            raise RuntimeError("OpenCharaAgent not available. Install from integrations/opencharaagent")
        if self.chara is None:
            self.chara = OpenCharaAgent()
        return self.chara
    
    def create_character(self, name: str, personality: Dict, 
                         background: str = "", traits: List[str] = None) -> Dict:
        """Create a new character with persistent personality."""
        chara = self._get_chara()
        character = chara.create_character(
            name=name,
            personality=personality,
            background=background,
            traits=traits or [],
        )
        self._characters[name] = character
        return character.to_dict()
    
    def create_world(self, name: str, description: str, 
                     rules: List[str] = None, locations: List[str] = None) -> Dict:
        """Create a persistent world for characters."""
        chara = self._get_chara()
        world = chara.create_world(
            name=name,
            description=description,
            rules=rules or [],
            locations=locations or [],
        )
        self._worlds[name] = world
        return world.to_dict()
    
    def add_character_to_world(self, character_name: str, world_name: str) -> bool:
        """Add character to a world."""
        if character_name not in self._characters or world_name not in self._worlds:
            return False
        # Would add character to world
        return True
    
    def generate_dialogue(self, characters: List[str], scenario: str,
                          max_turns: int = 10) -> Dict:
        """Generate multi-character dialogue."""
        chara = self._get_chara()
        char_objects = [self._characters[c] for c in characters if c in self._characters]
        
        dialogue = chara.generate_dialogue(
            characters=char_objects,
            scenario=scenario,
            max_turns=max_turns,
        )
        return dialogue.to_dict()
    
    def roleplay_scene(self, character: str, user_input: str, 
                       context: Dict = None) -> Dict:
        """Single character roleplay response."""
        chara = self._get_chara()
        character = self._characters.get(character)
        
        if not character:
            return {"error": "Character not found"}
        
        response = character.respond(
            user_input=user_input,
            context=context or {},
        )
        return response.to_dict()
    
    def develop_relationship(self, char1: str, char2: str, 
                             interaction: str) -> Dict:
        """Develop relationship between two characters."""
        if char1 not in self._characters or char2 not in self._characters:
            return {"error": "Character not found"}
        
        chara = self._get_chara()
        relationship = chara.develop_relationship(
            character1=self._characters[char1],
            character2=self._characters[char2],
            interaction=interaction,
        )
        return relationship.to_dict()
    
    def get_character_state(self, character_name: str) -> Dict:
        """Get full character state including memory, relationships, emotions."""
        if character_name not in self._characters:
            return {"error": "Character not found"}
        
        character = self._characters[character_name]
        return {
            "name": character.name,
            "personality": character.personality,
            "background": character.background,
            "traits": character.traits,
            "memory": character.memory.get_all(),
            "relationships": character.relationships.get_all(),
            "emotional_state": character.emotional_state,
            "current_location": character.current_location,
            "goals": character.goals,
        }
    
    def advance_time(self, world_name: str, duration: str) -> Dict:
        """Advance time in a world."""
        chara = self._get_chara()
        world = self._worlds.get(world_name)
        
        if not world:
            return {"error": "World not found"}
        
        return world.advance_time(duration)
    
    def create_narrative(self, world_name: str, prompt: str,
                         characters: List[str] = None) -> Dict:
        """Generate narrative in a world."""
        chara = self._get_chara()
        world = self._worlds.get(world_name)
        
        if not world:
            return {"error": "World not found"}
        
        char_objects = [self._characters[c] for c in characters 
                       if c in self._characters] if characters else None
        
        narrative = world.generate_narrative(
            prompt=prompt,
            characters=char_objects,
        )
        return narrative.to_dict()
    
    def get_character_memory(self, character_name: str, query: str = "") -> Dict:
        """Query character's memory."""
        if character_name not in self._characters:
            return {"error": "Character not found"}
        
        character = self._characters[character_name]
        return character.memory.query(query)


if __name__ == "__main__":
    adapter = OpenCharaAdapter()
    
    print("OpenCharaAgent Adapter initialized")
    
    # Create character
    char = adapter.create_character(
        name="Dr. Sarah Chen",
        personality={
            "openness": 0.9,
            "conscientiousness": 0.8,
            "extraversion": 0.6,
            "agreeableness": 0.7,
            "neuroticism": 0.3,
        },
        background="AI researcher specializing in viral content analysis",
        traits=["analytical", "curious", "empathetic", "detail-oriented"],
    )
    print(f"Created character: {char}")