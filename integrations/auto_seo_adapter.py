#!/usr/bin/env python3
"""
Auto SEO Marketing AI Adapter — Integrates automatic SEO content generation and optimization.

Features:
- Automated keyword research
- Content generation for SEO
- Technical SEO auditing
- Content optimization
- SERP tracking
- Internal linking automation
- Schema markup generation
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent / "automatic-seo-marketing-AI"))

try:
    from seo_ai import SEOAI, KeywordResearcher, ContentGenerator, TechnicalAuditor
    from seo_ai import SERPTracker, InternalLinker, SchemaGenerator
    SEOAI_AVAILABLE = True
except ImportError:
    SEOAI_AVAILABLE = False


class SEOAIAdapter:
    """
    Adapter for Automatic SEO Marketing AI.
    
    Features:
    - Automated keyword research with intent analysis
    - SEO-optimized content generation
    - Technical SEO auditing
    - Content optimization for target keywords
    - SERP position tracking
    - Internal linking automation
    - Schema markup generation
    - Content cluster creation
    """
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or {}
        self.seo_ai = None
    
    def _get_seo_ai(self):
        if not SEOAI_AVAILABLE:
            raise RuntimeError("SEO AI not available. Install from integrations/automatic-seo-marketing-AI")
        if self.seo_ai is None:
            self.seo_ai = SEOAI()
        return self.seo_ai
    
    def keyword_research(self, seed_keywords: List[str], 
                         location: str = "US", language: str = "en") -> Dict:
        """Comprehensive keyword research with intent analysis."""
        seo = self._get_seo_ai()
        researcher = seo.get_keyword_researcher()
        
        return researcher.research(
            seed_keywords=seed_keywords,
            location=location,
            language=language,
        )
    
    def generate_seo_content(self, keyword: str, content_type: str = "blog_post",
                             word_count: int = 2000, 
                             competitor_urls: List[str] = None) -> Dict:
        """Generate SEO-optimized content."""
        seo = self._get_seo_ai()
        generator = seo.get_content_generator()
        
        content = generator.generate(
            keyword=keyword,
            content_type=content_type,
            word_count=word_count,
            competitor_urls=competitor_urls,
        )
        
        return {
            "keyword": keyword,
            "content": content,
            "seo_score": content.get("seo_score", 0),
            "word_count": content.get("word_count", 0),
            "readability": content.get("readability", 0),
        }
    
    def technical_audit(self, url: str, depth: str = "full") -> Dict:
        """Comprehensive technical SEO audit."""
        seo = self._get_seo_ai()
        auditor = seo.get_technical_auditor()
        
        return auditor.audit(url=url, depth=depth)
    
    def optimize_content(self, content: str, target_keyword: str,
                         competitors: List[str] = None) -> Dict:
        """Optimize existing content for target keyword."""
        seo = self._get_seo_ai()
        generator = seo.get_content_generator()
        
        optimized = generator.optimize(
            content=content,
            target_keyword=target_keyword,
            competitors=competitors,
        )
        
        return {
            "original": content,
            "optimized": optimized,
            "improvements": generator.get_improvements(content, optimized),
        }
    
    def track_serp(self, keywords: List[str], location: str = "US",
                   device: str = "desktop") -> Dict:
        """Track SERP positions for keywords."""
        seo = self._get_seo_ai()
        tracker = seo.get_serp_tracker()
        
        return tracker.track(
            keywords=keywords,
            location=location,
            device=device,
        )
    
    def internal_linking(self, url: str, site_structure: Dict = None) -> Dict:
        """Automate internal linking."""
        seo = self._get_seo_ai()
        linker = seo.get_internal_linker()
        
        return linker.suggest_links(url=url, site_structure=site_structure)
    
    def generate_schema(self, content_type: str, data: Dict) -> Dict:
        """Generate schema markup."""
        seo = self._get_seo_ai()
        schema_gen = seo.get_schema_generator()
        
        return schema_gen.generate(content_type=content_type, data=data)
    
    def create_content_cluster(self, pillar_keyword: str, 
                               cluster_keywords: List[str]) -> Dict:
        """Create topic cluster with pillar and cluster content."""
        seo = self._get_seo_ai()
        generator = seo.get_content_generator()
        
        cluster = generator.create_cluster(
            pillar_keyword=pillar_keyword,
            cluster_keywords=cluster_keywords,
        )
        
        return {
            "pillar": pillar_keyword,
            "cluster_pages": len(cluster_keywords),
            "content_plan": cluster,
        }
    
    def content_audit(self, urls: List[str]) -> Dict:
        """Audit multiple pages for SEO issues."""
        seo = self._get_seo_ai()
        auditor = seo.get_technical_auditor()
        
        results = []
        for url in urls:
            audit = auditor.audit(url=url, depth="content")
            results.append({"url": url, "audit": audit})
        
        return {
            "total_pages": len(urls),
            "pages_with_issues": len([r for r in results if r["audit"].get("issues")]),
            "results": results,
        }


if __name__ == "__main__":
    adapter = SEOAIAdapter()
    
    print("SEO AI Adapter initialized")
    
    # Test keyword research
    print("\nKeyword research for 'AI marketing'...")
    result = adapter.keyword_research(["AI marketing", "marketing automation"])
    print(f"Found keywords: {len(result.get('keywords', []))}")