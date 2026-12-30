#!/usr/bin/env python3
"""
Content Studio — Unified content creation with viral optimization.

Provides content creation, branding, and platform optimization.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from enum import Enum
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from viralmind_adapter import ViralMindAdapter, ContentDraft, Provider  # noqa: E402


class ContentType(Enum):
    BLOG_POST = "blog_post"
    LINKEDIN_ARTICLE = "linkedin_article"
    TWITTER_THREAD = "twitter_thread"
    YOUTUBE_SCRIPT = "youtube_script"
    TIKTOK_SCRIPT = "tiktok_script"
    REEL_SCRIPT = "reel_script"
    NEWSLETTER = "newsletter"
    CASE_STUDY = "case_study"
    THOUGHT_LEADERSHIP = "thought_leadership"
    TUTORIAL = "tutorial"
    LISTICLE = "listicle"
    COMPARISON = "comparison"
    PRODUCT_REVIEW = "product_review"
    NEWS_ANALYSIS = "news_analysis"
    WHITEPAPER = "whitepaper"
    LANDING_PAGE = "landing_page"
    EMAIL_CAMPAIGN = "email_campaign"


class Tone(Enum):
    PROFESSIONAL = "professional"
    CONVERSATIONAL = "conversational"
    AUTHORITATIVE = "authoritative"
    FRIENDLY = "friendly"
    BOLD = "bold"
    EMPATHETIC = "empathetic"
    TECHNICAL = "technical"
    INSPIRATIONAL = "inspirational"
    CONTRARIAN = "contrarian"
    EDUCATIONAL = "educational"


@dataclass
class ContentBrief:
    """Structured content brief."""
    topic: str
    content_type: ContentType = ContentType.BLOG_POST
    platform: str = "blog"
    target_audience: str = ""
    key_messages: List[str] = None
    tone: Tone = Tone.PROFESSIONAL
    word_count: int = 1500
    keywords: List[str] = None
    viral_angles: List[str] = None
    psychological_hooks: List[str] = None
    brand_voice: str = ""
    reference_sources: List[str] = None
    cta: str = ""
    
    def __post_init__(self):
        if self.key_messages is None:
            self.key_messages = []
        if self.keywords is None:
            self.keywords = []
        if self.viral_angles is None:
            self.viral_angles = []
        if self.psychological_hooks is None:
            self.psychological_hooks = []
        if self.reference_sources is None:
            self.reference_sources = []


@dataclass
class StudioConfig:
    """Configuration for content studio."""
    default_platform: str = "blog"
    default_tone: str = "professional"
    default_word_count: int = 1500
    viral_threshold: float = 0.75
    auto_optimize: bool = True
    include_sources: bool = True
    include_cta: bool = True


@dataclass
class ContentResult:
    """Result of content creation."""
    content: str
    platform: str
    content_type: str
    viral_score: float
    word_count: int
    reading_time: int
    seo_score: float
    readability_score: float
    psychological_hooks: List[str]
    viral_hooks: List[str]
    seo_keywords: List[str]
    meta_description: str
    social_preview: Dict
    metadata: Dict


class ContentStudio:
    """
    Unified content studio with viral optimization.
    
    Features:
    - Multi-platform content creation (blog, LinkedIn, Twitter, YouTube, TikTok, etc.)
    - 15+ content types with platform-native formatting
    - 10 tones with psychological alignment
    - Viral optimization built-in
    - SEO optimization
    - Brand voice consistency
    - Multi-language support
    - A/B variant generation
    - Brand voice development
    """
    
    def __init__(self, config: Optional[Any] = None):
        self.config = config or StudioConfig()
        self._adapter = None
        self._brand_voices: Dict[str, Dict] = {}
    
    def _get_adapter(self):
        if not hasattr(self, '_adapter') or self._adapter is None:
            from viralmind_adapter import ViralMindAdapter
            self._adapter = ViralMindAdapter()
            if not self._adapter.is_available():
                self._adapter.initialize()
        return self._adapter
    
    def create(self, brief: ContentBrief) -> 'StudioContent':
        """Create content from brief."""
        adapter = self._get_adapter()
        
        # Convert brief to adapter format
        adapter_brief = {
            "topic": brief.topic,
            "platforms": [brief.platform],
            "brand_voice": brief.brand_voice,
            "viral_angles": brief.viral_angles,
            "psychological_hooks": brief.psychological_hooks,
        }
        
        # Create content
        draft = adapter.create_content(brief=brief.__dict__, platform=brief.platform)
        
        # Convert to StudioContent
        return StudioContent(
            content=draft.content,
            platform=brief.platform,
            content_type=brief.content_type.value,
            viral_score=draft.viral_score,
            word_count=len(draft.content.split()),
            reading_time=len(draft.content.split()) // 200,
            seo_score=0.0,  # Would need SEO analyzer
            readability_score=0.0,
            psychological_hooks=draft.psychological_hooks,
            viral_hooks=[],
            seo_keywords=brief.keywords or [],
            meta_description="",
            social_preview={},
            metadata=draft.metadata,
        )
    
    def create_batch(self, briefs: List[ContentBrief]) -> List['StudioContent']:
        """Create multiple content pieces."""
        return [self.create(b) for b in briefs]
    
    def create_viral_blog(self, topic: str, platform: str = "blog",
                          brand_voice: str = "", viral_threshold: float = 0.75) -> 'StudioContent':
        """Create viral-optimized blog post."""
        brief = ContentBrief(
            topic=topic,
            content_type=ContentType.BLOG_POST,
            platform=platform,
            brand_voice=brand_voice,
            viral_angles=self._get_viral_angles(topic, platform),
            psychological_hooks=self._get_psychological_hooks("growth"),
        )
        
        content = self.create(brief)
        
        # Auto-optimize if below threshold
        if content.viral_score < self.config.viral_threshold and self.config.auto_optimize:
            optimized = self.optimize(content.content, platform)
            return optimized
        
        return content
    
    def optimize(self, content: str, platform: str) -> 'StudioContent':
        """Optimize content for platform and viral potential."""
        adapter = self._get_adapter()
        optimized = adapter.optimize_for_platform(content, platform)
        
        return StudioContent(
            content=optimized.content,
            platform=platform,
            content_type=ContentType.BLOG_POST.value,
            viral_score=optimized.viral_score,
            word_count=len(optimized.content.split()),
            reading_time=len(optimized.content.split()) // 200,
            seo_score=0.0,
            readability_score=0.0,
            psychological_hooks=optimized.psychological_hooks,
            viral_hooks=[],
            seo_keywords=[],
            meta_description="",
            social_preview={},
            metadata=optimized.metadata,
        )
    
    def create_variants(self, content: str, platforms: List[str]) -> Dict[str, 'StudioContent']:
        """Create platform-native variants of content."""
        variants = {}
        for platform in platforms:
            optimized = self.optimize(content, platform)
            variants[platform] = optimized
        return variants
    
    def develop_brand_voice(self, brand_name: str, brief: Dict) -> Dict:
        """Develop brand voice using branding agency."""
        adapter = self._get_adapter()
        return adapter.develop_brand_voice({"brand_name": brand_name, **brief})
    
    def create_brand_guidelines(self, brand_data: Dict) -> Dict:
        """Create comprehensive brand guidelines."""
        adapter = self._get_adapter()
        return adapter.create_brand_guidelines(brand_data)
    
    def _get_viral_angles(self, topic: str, platform: str) -> List[str]:
        """Get viral angles for topic."""
        # Would integrate with trend researcher
        return [
            f"Why {topic} is changing everything",
            f"The hidden truth about {topic}",
            f"Data reveals: {topic} is not what you think",
            f"Framework: Mastering {topic} in 3 steps",
            f"Contrarian take: {topic} is overrated/underrated",
        ]
    
    def _get_psychological_hooks(self, archetype: str) -> List[str]:
        hooks_map = {
            "growth": ["question", "bold_claim", "data", "framework", "contrarian"],
            "analytical": ["data", "framework", "methodology", "evidence"],
            "visionary": ["vision", "future", "bold_claim", "possibility"],
            "empathetic": ["story", "relatability", "vulnerability", "transformation"],
            "authority": ["credentials", "case_study", "expert_opinion"],
            "balanced": ["question", "data", "story", "framework", "bold_claim"],
        }
        return hooks_map.get("growth", hooks_map["balanced"])


@dataclass
class StudioContent:
    """Structured content output from studio."""
    content: str
    platform: str
    content_type: str
    viral_score: float
    word_count: int
    reading_time: int
    seo_score: float
    readability_score: float
    psychological_hooks: List[str]
    viral_hooks: List[str]
    seo_keywords: List[str]
    meta_description: str
    social_preview: Dict
    metadata: Dict
    
    def to_dict(self) -> Dict:
        return {
            "content": self.content,
            "platform": self.platform,
            "content_type": self.content_type,
            "viral_score": self.viral_score,
            "word_count": self.word_count,
            "reading_time": self.reading_time,
            "seo_score": self.seo_score,
            "readability_score": self.readability_score,
            "psychological_hooks": self.psychological_hooks,
            "viral_hooks": self.viral_hooks,
            "seo_keywords": self.seo_keywords,
            "meta_description": self.meta_description,
            "social_preview": self.social_preview,
            "metadata": self.metadata,
        }


# Convenience functions
_default_studio = None


def get_studio(config=None) -> 'ContentStudio':
    global _default_studio
    if _default_studio is None:
        _default_studio = ContentStudio(config)
    return _default_studio


def create_content(brief: ContentBrief) -> StudioContent:
    return get_studio().create(brief)


def create_viral_blog(topic: str, platform: str = "blog", **kwargs) -> StudioContent:
    return get_studio().create_viral_blog(topic, platform, **kwargs)


def optimize_content(content: str, platform: str) -> StudioContent:
    return get_studio().optimize(content, platform)


def create_variants(content: str, platforms: List[str]) -> Dict[str, StudioContent]:
    return get_studio().create_variants(content, platforms)


def develop_brand_voice(brand_name: str, brief: Dict) -> Dict:
    return get_studio().develop_brand_voice(brand_name, brief)


if __name__ == "__main__":
    studio = ContentStudio()
    
    brief = ContentBrief(
        topic="AI marketing trends 2025",
        platform="blog",
        content_type=ContentType.BLOG_POST,
        tone=Type.AUTHORITATIVE,
        word_count=2000,
        viral_angles=["Data reveals: 340% ROI increase", "Framework: 5-step AI marketing"],
        psychological_hooks=["data", "framework", "bold_claim"],
    )
    
    content = studio.create(brief)
    print(f"Created: {content.word_count} words")
    print(f"Viral score: {content.viral_score:.3f}")
    print(f"Reading time: {content.reading_time} min")
    print(f"Preview: {content.content[:200]}...")