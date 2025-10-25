"""
Enhanced Job Description Generation API

This application generates personalized job descriptions by:
1. Researching company information using SerpAPI
2. Creating job descriptions that match company tone and culture
3. Matching relevant skills to the generated positions

Features:
- Company research and brand voice analysis
- Personalized job description generation
- Intelligent skill matching
- Professional error handling and logging
"""

import asyncio
import logging
from quart import Quart, request, jsonify
from quart_cors import cors
from typing import Dict, Optional

# Import configuration and services
from config import Config
from services import CompanyResearchService, JobDescriptionService, SkillMatchingService

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def create_app() -> Quart:
    """Create and configure the Quart application"""
    
    # Validate configuration
    try:
        Config.validate_config()
    except ValueError as e:
        logger.error(f"Configuration error: {e}")
        raise
    
    # Initialize Quart app
    app = Quart(__name__)
    app = cors(app, allow_origin=Config.CORS_ORIGINS)
    
    # Initialize services
    company_research_service = CompanyResearchService(Config.SERPAPI_KEY)
    job_description_service = JobDescriptionService(
        Config.OPENAI_API_KEY, 
        Config.OPENAI_MODEL
    )
    skill_matching_service = SkillMatchingService(
        Config.OPENAI_API_KEY,
        Config.OPENAI_MODEL
    )
    
    @app.route('/health', methods=['GET'])
    async def health_check():
        """Health check endpoint"""
        return jsonify({
            "status": "healthy",
            "message": "Job Description API is running",
            "version": "2.0.0"
        }), 200
    
    @app.route('/generate-job-description', methods=['GET'])
    async def generate_job_description():
        """
        Generate a personalized job description based on company information
        
        Query Parameters:
        - job_title (required): The job title/description to generate
        - company_name (optional): Company name for personalization
        - industry (optional): Industry sector for context
        
        Returns:
        - JobDescription: Job details in the specified format
        - MatchedSkills: Categorized skills matching the job
        """
        try:
            # Extract parameters
            job_title = request.args.get('job_title')
            company_name = request.args.get('company_name')
            industry = request.args.get('industry')
            
            # Validate required parameters
            if not job_title:
                return jsonify({
                    "error": "job_title parameter is required",
                    "example": "/generate-job-description?job_title=Senior Python Developer&company_name=TechCorp&industry=technology"
                }), 400
            
            logger.info(f"Generating job description for: {job_title}, Company: {company_name}, Industry: {industry}")
            
            # Step 1: Research company information (if company provided)
            company_info = {}
            if company_name:
                logger.info(f"Researching company: {company_name}")
                company_info = await company_research_service.research_company(
                    company_name, 
                    industry
                )
                logger.info(f"Company research completed for {company_name}")
            else:
                # Use default company info for generic job descriptions
                company_info = company_research_service._get_default_company_info(
                    "Your Company", 
                    industry
                )
                logger.info("Using default company information")
            
            # Step 2: Generate personalized job description
            logger.info("Generating personalized job description")
            job_description = await job_description_service.generate_personalized_job_description(
                job_title,
                company_info,
                Config.OPENAI_MAX_TOKENS,
                Config.OPENAI_TEMPERATURE
            )
            logger.info("Job description generated successfully")
            
            # Step 3: Match skills to the job description
            logger.info("Matching skills to job description")
            matched_skills = await skill_matching_service.match_skills_to_job_description(
                job_description,
                Config.OPENAI_MAX_TOKENS,
                Config.OPENAI_TEMPERATURE
            )
            logger.info("Skill matching completed")
            
            # Step 4: Format response to match the required structure
            # Remove company_context from job_description if it exists
            job_desc_clean = {k: v for k, v in job_description.items() if k != 'company_context'}
            
            response = {
                "JobDescription": job_desc_clean,
                "MatchedSkills": matched_skills
            }
            
            logger.info(f"Successfully generated job description response")
            return jsonify(response), 200
            
        except Exception as e:
            logger.error(f"Error generating job description: {str(e)}", exc_info=True)
            return jsonify({
                "error": {
                    "message": "Failed to generate job description",
                    "details": str(e),
                    "suggestion": "Please check your parameters and try again"
                }
            }), 500
    
    @app.route('/research-company', methods=['GET'])
    async def research_company():
        """
        Research company information endpoint
        
        Query Parameters:
        - company_name (required): Name of the company to research
        - industry (optional): Industry context for better results
        
        Returns:
        - Company information including tone, values, culture, etc.
        """
        try:
            company_name = request.args.get('company_name')
            industry = request.args.get('industry')
            
            if not company_name:
                return jsonify({
                    "error": "company_name parameter is required",
                    "example": "/research-company?company_name=Google&industry=technology"
                }), 400
            
            logger.info(f"Researching company: {company_name}")
            
            # Research company
            company_info = await company_research_service.research_company(
                company_name, 
                industry
            )
            
            response = {
                "success": True,
                "data": company_info,
                "metadata": {
                    "company_researched": company_name,
                    "industry_context": industry or "not specified"
                }
            }
            
            return jsonify(response), 200
            
        except Exception as e:
            logger.error(f"Error researching company: {str(e)}", exc_info=True)
            return jsonify({
                "success": False,
                "error": {
                    "message": "Failed to research company",
                    "details": str(e)
                }
            }), 500
    
    @app.errorhandler(404)
    async def not_found(error):
        """Handle 404 errors"""
        return jsonify({
            "error": "Endpoint not found",
            "available_endpoints": [
                "GET /health - Health check",
                "GET /generate-job-description - Generate personalized job descriptions",
                "GET /research-company - Research company information"
            ]
        }), 404
    
    @app.errorhandler(500)
    async def internal_error(error):
        """Handle 500 errors"""
        logger.error(f"Internal server error: {error}")
        return jsonify({
            "error": "Internal server error",
            "message": "An unexpected error occurred. Please try again later."
        }), 500
    
    return app

# Create the application instance
app = create_app()

if __name__ == '__main__':
    logger.info("Starting Job Description Generation API")
    logger.info(f"Server will run on {Config.HOST}:{Config.PORT}")
    
    app.run(
        host=Config.HOST,
        port=Config.PORT,
        debug=Config.DEBUG
    ) 