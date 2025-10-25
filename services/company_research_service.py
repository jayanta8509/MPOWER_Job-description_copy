import asyncio
import aiohttp
from typing import Dict, Optional, List
import re
import logging

logger = logging.getLogger(__name__)

# Try to import SerpAPI with fallback
try:
    from serpapi import GoogleSearch
    SERPAPI_AVAILABLE = True
except ImportError:
    logger.warning("SerpAPI not available. Company research will use fallback mode.")
    SERPAPI_AVAILABLE = False
    GoogleSearch = None

class CompanyResearchService:
    """Service for researching company information using SerpAPI"""
    
    def __init__(self, serpapi_key: str):
        self.serpapi_key = serpapi_key
        self.serpapi_available = SERPAPI_AVAILABLE and bool(serpapi_key)
        
        if not self.serpapi_available:
            logger.info("SerpAPI unavailable or no key provided. Using fallback company research.")
    
    async def research_company(self, company_name: str, industry: str = None) -> Dict:
        """
        Research company information to extract tone, style, and brand voice
        
        Args:
            company_name: Name of the company
            industry: Industry sector (optional)
            
        Returns:
            Dictionary containing company information
        """
        if not self.serpapi_available:
            logger.info(f"Using fallback research for {company_name}")
            return self._get_enhanced_default_company_info(company_name, industry)
        
        try:
            # Construct search queries
            queries = self._build_search_queries(company_name, industry)
            
            # Execute searches
            search_results = []
            for query in queries:
                result = await self._execute_search(query)
                if result:
                    search_results.extend(result)
            
            # Extract and analyze company information
            company_info = await self._analyze_company_data(search_results, company_name)
            
            return company_info
            
        except Exception as e:
            logger.error(f"Error researching company {company_name}: {str(e)}")
            return self._get_enhanced_default_company_info(company_name, industry)
    
    def _build_search_queries(self, company_name: str, industry: str = None) -> List[str]:
        """Build search queries to gather comprehensive company information"""
        base_queries = [
            f"{company_name} company culture values mission",
            f"{company_name} about us company description",
            f"{company_name} careers jobs workplace",
            f"{company_name} company website official"
        ]
        
        if industry:
            base_queries.append(f"{company_name} {industry} company profile")
        
        return base_queries
    
    async def _execute_search(self, query: str) -> Optional[List[Dict]]:
        """Execute a single search query using SerpAPI"""
        if not self.serpapi_available:
            return None
            
        try:
            params = {
                "q": query,
                "api_key": self.serpapi_key,
                "num": 3,
                "engine": "google"
            }
            search = GoogleSearch(params)
            results = search.get_dict()
            organic_results = results.get("organic_results", [])
            
            # Extract relevant information from search results
            extracted_info = []
            for result in organic_results:
                info = {
                    "title": result.get("title", ""),
                    "snippet": result.get("snippet", ""),
                    "link": result.get("link", ""),
                    "source": result.get("source", "")
                }
                extracted_info.append(info)
            
            return extracted_info
            
        except Exception as e:
            logger.error(f"Error executing search for query '{query}': {str(e)}")
            return None
    
    async def _analyze_company_data(self, search_results: List[Dict], company_name: str) -> Dict:
        """Analyze search results to extract company characteristics"""
        
        # Combine all text content
        all_text = ""
        official_sources = []
        
        for result in search_results:
            all_text += f"{result.get('title', '')} {result.get('snippet', '')} "
            
            # Identify official company sources
            link = result.get('link', '').lower()
            if any(domain in link for domain in [company_name.lower().replace(' ', ''), 'careers', 'about']):
                official_sources.append(result)
        
        # Extract company characteristics
        company_info = {
            "company_name": company_name,
            "tone_style": self._extract_tone_and_style(all_text, official_sources),
            "industry_focus": self._extract_industry_info(all_text),
            "company_values": self._extract_company_values(all_text),
            "work_culture": self._extract_work_culture(all_text),
            "brand_voice": self._extract_brand_voice(all_text, official_sources),
            "company_size": self._extract_company_size(all_text),
            "specializations": self._extract_specializations(all_text)
        }
        
        return company_info
    
    def _extract_tone_and_style(self, text: str, official_sources: List[Dict]) -> Dict:
        """Extract tone and communication style indicators"""
        tone_indicators = {
            "professional": ["professional", "excellence", "expertise", "quality", "standards"],
            "innovative": ["innovation", "cutting-edge", "technology", "future", "digital"],
            "collaborative": ["team", "collaboration", "together", "partnership", "community"],
            "customer_focused": ["customer", "client", "service", "satisfaction", "experience"],
            "growth_oriented": ["growth", "development", "career", "opportunity", "advancement"],
            "casual": ["fun", "flexible", "relaxed", "casual", "friendly"],
            "formal": ["corporate", "enterprise", "established", "traditional", "institutional"]
        }
        
        text_lower = text.lower()
        tone_scores = {}
        
        for tone, keywords in tone_indicators.items():
            score = sum(text_lower.count(keyword) for keyword in keywords)
            if score > 0:
                tone_scores[tone] = score
        
        # Determine primary tone
        primary_tone = max(tone_scores.items(), key=lambda x: x[1])[0] if tone_scores else "professional"
        
        return {
            "primary_tone": primary_tone,
            "tone_scores": tone_scores,
            "communication_style": "formal" if primary_tone in ["professional", "formal"] else "approachable"
        }
    
    def _extract_industry_info(self, text: str) -> str:
        """Extract industry information from text"""
        industry_keywords = {
            "technology": ["software", "tech", "AI", "digital", "cloud", "development"],
            "healthcare": ["health", "medical", "care", "patient", "clinical"],
            "finance": ["financial", "bank", "investment", "trading", "fintech"],
            "retail": ["retail", "commerce", "shopping", "consumer", "sales"],
            "education": ["education", "learning", "school", "university", "training"],
            "manufacturing": ["manufacturing", "production", "industrial", "factory"]
        }
        
        text_lower = text.lower()
        industry_scores = {}
        
        for industry, keywords in industry_keywords.items():
            score = sum(text_lower.count(keyword) for keyword in keywords)
            if score > 0:
                industry_scores[industry] = score
        
        return max(industry_scores.items(), key=lambda x: x[1])[0] if industry_scores else "general"
    
    def _extract_company_values(self, text: str) -> List[str]:
        """Extract company values from text"""
        value_keywords = [
            "integrity", "innovation", "excellence", "collaboration", "diversity",
            "inclusion", "sustainability", "transparency", "accountability", "quality",
            "customer focus", "teamwork", "respect", "trust", "growth"
        ]
        
        text_lower = text.lower()
        found_values = []
        
        for value in value_keywords:
            if value in text_lower:
                found_values.append(value.title())
        
        return found_values[:5]  # Return top 5 values
    
    def _extract_work_culture(self, text: str) -> Dict:
        """Extract work culture information"""
        culture_keywords = {
            "remote_friendly": ["remote", "work from home", "flexible", "hybrid"],
            "fast_paced": ["fast-paced", "dynamic", "agile", "rapid"],
            "collaborative": ["collaborative", "team-oriented", "cross-functional"],
            "innovative": ["innovative", "creative", "cutting-edge", "pioneering"],
            "inclusive": ["diverse", "inclusive", "belonging", "equity"]
        }
        
        text_lower = text.lower()
        culture_traits = []
        
        for trait, keywords in culture_keywords.items():
            if any(keyword in text_lower for keyword in keywords):
                culture_traits.append(trait.replace("_", " ").title())
        
        return {
            "traits": culture_traits,
            "work_environment": "flexible" if "remote_friendly" in culture_traits else "office_based"
        }
    
    def _extract_brand_voice(self, text: str, official_sources: List[Dict]) -> Dict:
        """Extract brand voice characteristics"""
        # Focus on official sources for brand voice
        official_text = ""
        for source in official_sources:
            official_text += f"{source.get('title', '')} {source.get('snippet', '')} "
        
        analysis_text = official_text if official_text else text
        
        voice_indicators = {
            "authoritative": ["leader", "expertise", "authority", "expert"],
            "friendly": ["friendly", "welcoming", "approachable", "warm"],
            "innovative": ["innovative", "forward-thinking", "pioneering", "breakthrough"],
            "trustworthy": ["trusted", "reliable", "dependable", "secure"],
            "energetic": ["dynamic", "energetic", "exciting", "vibrant"]
        }
        
        text_lower = analysis_text.lower()
        voice_scores = {}
        
        for voice, keywords in voice_indicators.items():
            score = sum(text_lower.count(keyword) for keyword in keywords)
            if score > 0:
                voice_scores[voice] = score
        
        primary_voice = max(voice_scores.items(), key=lambda x: x[1])[0] if voice_scores else "professional"
        
        return {
            "primary_voice": primary_voice,
            "voice_characteristics": list(voice_scores.keys())[:3]
        }
    
    def _extract_company_size(self, text: str) -> str:
        """Extract company size information"""
        size_indicators = {
            "startup": ["startup", "founded recently", "new company"],
            "small": ["small business", "boutique", "local"],
            "medium": ["medium-sized", "growing company", "expanding"],
            "large": ["large corporation", "multinational", "enterprise", "global"],
            "fortune": ["fortune 500", "fortune 1000", "public company"]
        }
        
        text_lower = text.lower()
        
        for size, keywords in size_indicators.items():
            if any(keyword in text_lower for keyword in keywords):
                return size
        
        return "medium"  # Default assumption
    
    def _extract_specializations(self, text: str) -> List[str]:
        """Extract company specializations and expertise areas"""
        text_lower = text.lower()
        specializations = []
        
        # Look for common business specializations
        spec_patterns = [
            r"specialize[s]? in ([^.]+)",
            r"expert[s]? in ([^.]+)",
            r"focus[es]? on ([^.]+)",
            r"leader in ([^.]+)"
        ]
        
        for pattern in spec_patterns:
            matches = re.findall(pattern, text_lower)
            for match in matches:
                clean_spec = match.strip().title()
                if len(clean_spec) < 50:  # Avoid overly long descriptions
                    specializations.append(clean_spec)
        
        return specializations[:3]  # Return top 3 specializations
    
    def _get_enhanced_default_company_info(self, company_name: str, industry: str = None) -> Dict:
        """Return enhanced default company information based on known patterns"""
        
        # Create more intelligent defaults based on company name and industry
        enhanced_defaults = self._create_intelligent_defaults(company_name, industry)
        
        return {
            "company_name": company_name,
            "tone_style": enhanced_defaults["tone_style"],
            "industry_focus": enhanced_defaults["industry_focus"],
            "company_values": enhanced_defaults["company_values"],
            "work_culture": enhanced_defaults["work_culture"],
            "brand_voice": enhanced_defaults["brand_voice"],
            "company_size": enhanced_defaults["company_size"],
            "specializations": enhanced_defaults["specializations"],
            "research_status": "fallback_mode"
        }
    
    def _create_intelligent_defaults(self, company_name: str, industry: str = None) -> Dict:
        """Create intelligent defaults based on company name and industry patterns"""
        
        company_lower = company_name.lower()
        
        # Industry-specific defaults
        if industry == "technology" or any(word in company_lower for word in ["tech", "software", "digital", "app", "ai", "cloud"]):
            return {
                "tone_style": {
                    "primary_tone": "innovative",
                    "tone_scores": {"innovative": 3, "professional": 2},
                    "communication_style": "approachable"
                },
                "industry_focus": "technology",
                "company_values": ["Innovation", "Excellence", "Collaboration", "Growth"],
                "work_culture": {
                    "traits": ["Innovative", "Fast Paced", "Collaborative"],
                    "work_environment": "flexible"
                },
                "brand_voice": {
                    "primary_voice": "innovative",
                    "voice_characteristics": ["innovative", "energetic", "friendly"]
                },
                "company_size": "medium",
                "specializations": ["Technology Solutions", "Software Development"]
            }
        
        elif industry == "healthcare" or any(word in company_lower for word in ["health", "medical", "care", "hospital"]):
            return {
                "tone_style": {
                    "primary_tone": "professional",
                    "tone_scores": {"professional": 3, "customer_focused": 2},
                    "communication_style": "formal"
                },
                "industry_focus": "healthcare",
                "company_values": ["Excellence", "Integrity", "Quality", "Patient Care"],
                "work_culture": {
                    "traits": ["Professional", "Caring", "Quality Focused"],
                    "work_environment": "office_based"
                },
                "brand_voice": {
                    "primary_voice": "trustworthy",
                    "voice_characteristics": ["trustworthy", "authoritative", "friendly"]
                },
                "company_size": "large",
                "specializations": ["Healthcare Services", "Patient Care"]
            }
        
        # Default professional profile
        return {
            "tone_style": {
                "primary_tone": "professional",
                "tone_scores": {"professional": 2, "collaborative": 1},
                "communication_style": "formal"
            },
            "industry_focus": industry or "general",
            "company_values": ["Excellence", "Innovation", "Integrity", "Quality"],
            "work_culture": {
                "traits": ["Professional", "Collaborative"],
                "work_environment": "office_based"
            },
            "brand_voice": {
                "primary_voice": "professional",
                "voice_characteristics": ["authoritative", "trustworthy"]
            },
            "company_size": "medium",
            "specializations": ["Business Solutions"]
        }
    
    def _get_default_company_info(self, company_name: str, industry: str = None) -> Dict:
        """Return basic default company information when research fails"""
        return self._get_enhanced_default_company_info(company_name, industry) 