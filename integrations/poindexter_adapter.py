#!/usr/bin/env python3
"""
Poindexter Adapter — Integrates Poindexter's local-first AI content factory.

Poindexter features:
- Local-first via Ollama, $0 API costs
- Topic discovery → research → writing → multi-model QA review → publish
- Headless CMS via static JSON export
- Podcast episodes, AI images, text-to-video clips
- LangGraph pipeline orchestration
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent / "poindexter"))

try:
    from poindexter import Poindexter, TopicDiscovery, Researcher, Writer, Reviewer, Publisher
    POINDEXTER_AVAILABLE = True
except ImportError:
    POINDEXTER_AVAILABLE = False


class ContentFormat(Enum):
    BLOG_POST = "blog_post"
    PODCAST = "podcast"
    IMAGE = "image"
    VIDEO_CLIP = "video_clip"
    NEWSLETTER = "newsletter"


@dataclass
class PoindexterConfig:
    use_local_llm: bool = True
    ollama_model: str = "llama3.1:70b"
    cloud_fallback: bool = True
    review_enabled: bool = True
    podcast_enabled: bool = True
    image_generation: bool = True
    video_clips: bool = False


class PoindexterAdapter:
    """
    Adapter for Poindexter — local-first AI content factory.
    
    Features:
    - Topic discovery from RSS, HN, GitHub, custom sources
    - Deep research with citations
    - Long-form writing with brand voice
    - Multi-model QA review (local + cloud)
    - Headless CMS via static JSON export
    - Podcast, image, video generation
    - Scheduled publishing via cron
    """
    
    def __init__(self, config: Optional[PoindexterConfig] = None):
        self.config = config or PoindexterConfig()
        self.poindexter = None
        self._pipeline = None
    
    def _get_poindexter(self):
        if not POINDEXTER_AVAILABLE:
            raise RuntimeError("Poindexter not available. Install from integrations/poindexter")
        if self.poindexter is None:
            self.poindexter = Poindexter(
                use_local_llm=self.config.use_local_llm,
                ollama_model=self.config.ollama_model,
                cloud_fallback=self.config.cloud_fallback,
            )
        return self.poindexter
    
    def discover_topics(self, sources: List[str] = None, count: int = 10) -> List[Dict]:
        """Discover trending topics from configured sources."""
        poindexter = self._get_poindexter()
        discovery = poindexter.get_topic_discovery()
        
        sources = sources or ["hackernews", "github_trending", "rss_feeds", "twitter_lists"]
        topics = discovery.discover(sources=sources, limit=count)
        
        return topics
    
    def run_full_pipeline(self, topic: str, formats: List[ContentFormat] = None) -> Dict:
        """Run complete Poindexter pipeline for a topic."""
        poindexter = self._get_poindexter()
        
        formats = formats or [ContentFormat.BLOG_POST]
        if self.config.podcast_enabled:
            formats.append(ContentFormat.PODCAST)
        if self.config.image_generation:
            formats.append(ContentFormat.IMAGE)
        if self.config.video_clips:
            formats.append(ContentFormat.VIDEO_CLIP)
        
        result = poindexter.run_pipeline(
            topic=topic,
            formats=[f.value for f in formats],
            review_enabled=self.config.review_enabled,
        )
        
        return result
    
    def run_scheduled_factory(self, config: Dict) -> Dict:
        """Run scheduled content factory from config."""
        poindexter = self._get_poindexter()
        
        # Configure scheduled runs
        result = poindexter.run_scheduled(
            niche=config.get("niche", "AI marketing"),
            frequency=config.get("frequency", "daily"),
            formats=config.get("formats", ["blog_post"]),
            review=config.get("review", True),
            auto_publish=config.get("auto_publish", False),
        )
        
        return result
    
    def export_headless_cms(self, output_dir: str) -> Dict:
        """Export all content as static JSON for headless CMS."""
        poindexter = self._get_poindexter()
        
        result = poindexter.export_static(
            output_dir=output_dir,
            include_metadata=True,
            include_media=True,
        )
        
        return result
    
    def generate_podcast(self, blog_post_path: str, voice: str = "default") -> Dict:
        """Generate podcast episode from blog post."""
        if not self.config.podcast_enabled:
            return {"error": "Podcast generation not enabled"}
        
        poindexter = self._get_poindexter()
        return poindexter.generate_podcast(
            source=blog_post_path,
            voice=voice,
        )
    
    def generate_media_assets(self, blog_post_path: str) -> Dict:
        """Generate AI images and video clips for blog post."""
        poindexter = self._get_poindexter()
        
        assets = {}
        
        if self.config.image_generation:
            assets["images"] = poindexter.generate_images(blog_post_path)
        
        if self.config.video_clips:
            assets["video_clips"] = poindexter.generate_video_clips(blog_post_path)
        
        return assets
    
    def get_pipeline_status(self) -> Dict:
        """Get pipeline status and metrics."""
        if not self.poindexter:
            return {"status": "not_initialized"}
        
        return self.poindexter.get_status()


# Convenience
_poindexter_adapter = None


def get_poindexter_adapter(config: Optional[PoindexterConfig] = None) -> PoindexterAdapter:
    global _poindexter_adapter
    if _poindexter_adapter is None:
        _poindexter_adapter = PoindexterAdapter(config)
    return _poindexter_adapter


if __name__ == "__main__":
    adapter = PoindexterAdapter(PoindexterConfig(use_local_llm=True))
    
    print("Discovering topics...")
    topics = adapter.discover_topics(count=5)
    for t in topics:
        print(f"  {t['title']} ({t['source']})")
    
    print("\nRunning pipeline for sample topic...")
    result = adapter.run_full_pipeline("AI marketing automation")
    print(f"Pipeline result: {result.get('status')}")