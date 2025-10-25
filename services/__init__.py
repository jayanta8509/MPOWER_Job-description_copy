"""
Services package for the job description generation application.

This package contains all the business logic services:
- CompanyResearchService: For researching company information using SerpAPI
- JobDescriptionService: For generating personalized job descriptions
- SkillMatchingService: For matching skills to job descriptions
"""

from .company_research_service import CompanyResearchService
from .job_description_service import JobDescriptionService
from .skill_matching_service import SkillMatchingService

__all__ = [
    'CompanyResearchService',
    'JobDescriptionService', 
    'SkillMatchingService'
] 