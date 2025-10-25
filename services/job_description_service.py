import json
import logging
from typing import Dict, List, Optional
from openai import AsyncOpenAI

logger = logging.getLogger(__name__)

class JobDescriptionService:
    """Service for generating personalized job descriptions"""
    
    def __init__(self, openai_api_key: str, model: str = "gpt-4o-mini"):
        self.client = AsyncOpenAI(api_key=openai_api_key)
        self.model = model
    
    async def generate_personalized_job_description(
        self, 
        job_title: str, 
        company_info: Dict, 
        max_tokens: int = 1500,
        temperature: float = 0.0
    ) -> Dict:
        """
        Generate a personalized job description based on company information
        
        Args:
            job_title: The job title/description to generate
            company_info: Company research information
            max_tokens: Maximum tokens for OpenAI response
            temperature: Temperature for creativity
            
        Returns:
            Generated job description dictionary in the specified format
        """
        try:
            # Create personalized prompt
            prompt = self._create_personalized_prompt(job_title, company_info)
            
            # Call OpenAI API
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system", 
                        "content": self._get_system_prompt(company_info)
                    },
                    {
                        "role": "user", 
                        "content": prompt
                    }
                ],
                response_format={"type": "json_object"},
                max_tokens=max_tokens,
                temperature=temperature
            )
            
            # Parse response
            job_description = json.loads(response.choices[0].message.content)
            
            # Return only the core job description fields, no additional context
            return job_description
            
        except Exception as e:
            logger.error(f"Error generating job description: {str(e)}")
            raise Exception(f"Failed to generate job description: {str(e)}")
    
    def _get_system_prompt(self, company_info: Dict) -> str:
        """Create a system prompt based on company information"""
        
        company_name = company_info.get("company_name", "the company")
        tone = company_info.get("tone_style", {}).get("primary_tone", "professional")
        communication_style = company_info.get("tone_style", {}).get("communication_style", "formal")
        brand_voice = company_info.get("brand_voice", {}).get("primary_voice", "professional")
        
        system_prompt = f"""You are an expert HR professional creating job descriptions for {company_name}. 

COMPANY CONTEXT:
- Communication Tone: {tone}
- Communication Style: {communication_style}
- Brand Voice: {brand_voice}
- Industry: {company_info.get('industry_focus', 'general')}

WRITING GUIDELINES:
- Match the company's {tone} tone throughout the job description
- Use {communication_style} language that reflects their {brand_voice} brand voice
- Incorporate the company's values and culture naturally
- Make the content feel authentic to this specific company
- Avoid generic corporate speak - make it personalized and engaging

Respond with a JSON object in the exact format specified that reflects {company_name}'s unique voice and culture."""

        return system_prompt
    
    def _create_personalized_prompt(self, job_title: str, company_info: Dict) -> str:
        """Create a personalized prompt incorporating company information"""
        
        # Extract company details
        company_name = company_info.get("company_name", "")
        values = company_info.get("company_values", [])
        culture_traits = company_info.get("work_culture", {}).get("traits", [])
        specializations = company_info.get("specializations", [])
        company_size = company_info.get("company_size", "medium")
        work_environment = company_info.get("work_culture", {}).get("work_environment", "office_based")
        
        # Build company context string
        company_context = f"""
COMPANY INFORMATION:
Company: {company_name}
Industry: {company_info.get('industry_focus', 'general')}
Size: {company_size}
Work Environment: {work_environment}
Core Values: {', '.join(values) if values else 'Excellence, Innovation, Integrity'}
Culture Traits: {', '.join(culture_traits) if culture_traits else 'Professional, Collaborative'}
Specializations: {', '.join(specializations) if specializations else 'Not specified'}
"""
        
        prompt = f"""
Create a personalized job description for the following position at {company_name}:

JOB REQUEST: {job_title}

{company_context}

PERSONALIZATION REQUIREMENTS:
1. Reflect {company_name}'s specific values: {', '.join(values) if values else 'core business values'}
2. Match the company's culture traits: {', '.join(culture_traits) if culture_traits else 'professional environment'}
3. Consider the {work_environment} work environment
4. Incorporate industry-specific terminology for {company_info.get('industry_focus', 'general')} sector
5. Adjust complexity and seniority based on the requested role

ENHANCED GUIDELINES:

**Extract Key Information:**
- Job Role: Identify the main function and adjust title to reflect {company_name}'s naming conventions
- Experience Level: Determine appropriate seniority level
- Company Alignment: Ensure role fits {company_name}'s culture and values

**Generate Job Description Components:**

**Job Title:**
- Create a title that sounds authentic to {company_name}
- Reflect their industry ({company_info.get('industry_focus', 'general')}) and culture

**Job Description:**
- Write 2-4 sentences that capture {company_name}'s voice
- Emphasize how this role contributes to their mission and values
- Mention the {work_environment} work environment if relevant

**Qualifications:**
- Include education, experience, and certifications
- Add {company_name}-specific requirements that align with their values: {', '.join(values[:3]) if values else 'excellence and innovation'}
- Consider industry-specific needs for {company_info.get('industry_focus', 'general')} sector

**Required Skills:**
- Adjust skill count based on experience level:
  * Entry-Level: 4-6 foundational skills
  * Mid-Level: 8-12 intermediate skills  
  * Senior/Lead: 14-18 advanced skills
- Include both technical and soft skills that match {company_name}'s culture

**Preferred Skills:**
- Additional desirable skills that enhance fit for {company_name}
- Include skills that support their specializations: {', '.join(specializations) if specializations else 'business growth'}
- Match experience level expectations

**Key Responsibilities:**
- Detail primary duties that reflect {company_name}'s way of working
- Include culture-specific responsibilities (e.g., if collaborative culture, emphasize teamwork)
- Add {work_environment}-specific tasks if relevant
- Incorporate growth and development opportunities that align with their values

**Tone and Language:**
- Use language that feels authentic to {company_name}
- Match their communication style and brand voice
- Incorporate their values naturally throughout
- Avoid generic corporate language

**REQUIRED OUTPUT FORMAT:**
Return ONLY a JSON object with these exact field names (no additional fields):
{{
  "Job Title": "string",
  "Job Description": "string", 
  "Qualifications": [
    "string",
    "string",
    ...
  ],
  "Required Skills": [
    "string",
    "string", 
    ...
  ],
  "Preferred Skills": [
    "string",
    "string",
    ...
  ],
  "Key Responsibilities": [
    "string",
    "string",
    ...
  ]
}}

IMPORTANT: Return ONLY the JSON object with these exact field names. Do not include any additional fields or metadata.
"""
        
        return prompt 