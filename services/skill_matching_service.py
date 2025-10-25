import json
import logging
from typing import Dict, List
from openai import AsyncOpenAI

logger = logging.getLogger(__name__)

class SkillMatchingService:
    """Service for matching job descriptions with relevant skills"""
    
    def __init__(self, openai_api_key: str, model: str = "gpt-4o-mini"):
        self.client = AsyncOpenAI(api_key=openai_api_key)
        self.model = model
        self.overall_skills = self._load_skills_database()
    
    def _load_skills_database(self) -> List[Dict]:
        """Load the predefined skills database - matches production data structure"""
        return [
            {
                'communication': [
                    {'id': 1, 'communicationName': 'Verbal Communication', 'communicationDescription': 'The ability to verbally convey information, thoughts, or ideas to others.'},
                    {'id': 2, 'communicationName': 'Written Communication', 'communicationDescription': 'The ability to convey information, thoughts, or ideas in written form to others.'},
                    {'id': 3, 'communicationName': 'Listening', 'communicationDescription': 'The ability to understand the emotions, intentions and messages behind words to foster meaningful connections and effective interactions.'},
                    {'id': 4, 'communicationName': 'Communication - hybrid/remote', 'communicationDescription': 'The ability to effectively exchange information, thoughts, and ideas with others in various channels such as verbal, written, and non-verbal.'},
                    {'id': 5, 'communicationName': 'Presentation', 'communicationDescription': 'The ability to effectively convey ideas or information to an audience.'},
                    {'id': 6, 'communicationName': 'Negotiation', 'communicationDescription': 'The ability to strategically guide a discussion between two or more parties aimed at reaching an agreement or a solution.'},
                    {'id': 7, 'communicationName': 'Social Media', 'communicationDescription': 'The ability to create, manage, and leverage social media platforms to reach and engage with a target audience, promote brand awareness, and drive business objectives.'},
                    {'id': 8, 'communicationName': 'Customer Service', 'communicationDescription': 'The ability to provide assistance and guidance to people before, during, and after they utilize the company\'s products or services.'},
                    {'id': 9, 'communicationName': 'Public Speaking', 'communicationDescription': 'The ability to effectively deliver a message to engage, inform, and persuade an audience.'}
                ]
            },
            {
                'leadership': [
                    {'id': 1, 'leadershipName': 'Management', 'leadershipDescription': 'The ability to plan, organize, and coordinate resources in order to achieve specific goals and objectives.'},
                    {'id': 2, 'leadershipName': 'Leadership', 'leadershipDescription': 'The ability to motivate and guide a group of people toward achieving a common goal or objective.'},
                    {'id': 3, 'leadershipName': 'Mentorship', 'leadershipDescription': 'The ability to provide guidance and support to others in their personal and professional development.'},
                    {'id': 4, 'leadershipName': 'Decision Making', 'leadershipDescription': 'The ability to analyze information, evaluate options, and make logical decisions that align with goals and objectives.'},
                    {'id': 5, 'leadershipName': 'Project Management', 'leadershipDescription': 'The ability to use specific knowledge, skills, tools, and techniques to achieve specific project objectives and deliver value.'},
                    {'id': 6, 'leadershipName': 'Advocacy', 'leadershipDescription': 'The ability to defend, promote, and support a cause or issue.'},
                    {'id': 7, 'leadershipName': 'Risk Management', 'leadershipDescription': 'The ability to identify, assess, prioritize, and mitigate potential risks and uncertainties that may cause harm and/or negatively impact the success of a project or organization.'},
                    {'id': 8, 'leadershipName': 'Thought Leadership', 'leadershipDescription': 'The ability to develop and communicate innovative and insightful ideas and perspectives that position an individual or organization as a trusted authority in one\'s industry or field.'}
                ]
            },
            {
                'metacognition': [
                    {'id': 1, 'metacognitionName': 'Detail Oriented', 'metacognitionDescription': 'The ability to pay close attention to the small details of a task and to be aware of all details impactful to a task.'},
                    {'id': 2, 'metacognitionName': 'Planning', 'metacognitionDescription': 'The ability to pay close attention to the small details of a task and to be aware of all details impactful to a task.'},
                    {'id': 3, 'metacognitionName': 'Teaching', 'metacognitionDescription': 'The ability to effectively impart or convey knowledge, skills, and/or values to others.'},
                    {'id': 4, 'metacognitionName': 'Organizational Skills', 'metacognitionDescription': 'The ability to identify the appropriate resources needed to complete a task and implement those resources effectively to facilitate the thorough completion of a task.'},
                    {'id': 5, 'metacognitionName': 'Time Management', 'metacognitionDescription': 'The ability to estimate how long it takes to complete a task, to assess the progress of a task against the timeline for completion.'},
                    {'id': 6, 'metacognitionName': 'Adaptability', 'metacognitionDescription': 'The ability to be flexible to changing circumstances and understand the impact of changes to task timelines in order to adjust plans efficiently.'},
                    {'id': 7, 'metacognitionName': 'Goal Setting', 'metacognitionDescription': 'The ability to establish clear and achievable objectives and to develop a plan to achieve them.'},
                    {'id': 8, 'metacognitionName': 'Constructive Feedback', 'metacognitionDescription': 'The ability to provide specific and actionable feedback to colleagues or employees with the aim of improving their performance and achieving organizational goals.'}
                ]
            },
            {
                'criticalThinking': [
                    {'id': 1, 'criticalThinkingName': 'Problem Solving', 'criticalThinkingDescription': 'The ability to define a problem, determine the cause of the problem, evaluate alternatives for a solution, and implement a solution.'},
                    {'id': 2, 'criticalThinkingName': 'Research', 'criticalThinkingDescription': 'The ability to gather and analyze information systematically to gain insights and solve problems.'},
                    {'id': 3, 'criticalThinkingName': 'Prioritization', 'criticalThinkingDescription': 'The ability to effectively organize and manage tasks according to their level of importance and urgency.'},
                    {'id': 4, 'criticalThinkingName': 'Investigation', 'criticalThinkingDescription': 'The ability to gather and analyze information from various sources to identify and resolve problems or issues.'},
                    {'id': 5, 'criticalThinkingName': 'Critical Thinking', 'criticalThinkingDescription': 'The ability to analyze and evaluate information in order to make objective and informed decisions.'},
                    {'id': 6, 'criticalThinkingName': 'Intellectual Curiosity', 'criticalThinkingDescription': 'The ability to show willingness and desire to seek knowledge and understand new information by asking questions, exploring ideas, and continuously learning.'},
                    {'id': 7, 'criticalThinkingName': 'Analytical Thinking', 'criticalThinkingDescription': 'The ability to evaluate and interpret complex information to draw insights and make informed decisions.'}
                ]
            },
            {
                'collaboration': [
                    {'id': 1, 'collaborationName': 'Interpersonal Relationships', 'collaborationDescription': 'The ability to communicate effectively and build relationships with others by considering other\'s thoughts, emotions, and perspectives.'},
                    {'id': 2, 'collaborationName': 'Coordinating', 'collaborationDescription': 'The ability to understand priorities and apply them to the organization of time, people, and resources to achieve a common goal.'},
                    {'id': 3, 'collaborationName': 'Teamwork/Team Oriented', 'collaborationDescription': 'The ability to contribute to a team by clearly communicating one\'s work, leveraging one\'s unique strengths, and being adaptable in the face of change to continue working towards the common goal.'},
                    {'id': 4, 'collaborationName': 'Scheduling', 'collaborationDescription': 'The ability to manage time and resource constraints in order to plan for the completion of tasks in a way that maximizes the efficiency of the plan and does not create a burden for those involved in the scheduled events.'},
                    {'id': 5, 'collaborationName': 'Team Building', 'collaborationDescription': 'The ability to effectively organize a team through actions that contribute to the team\'s cohesiveness by enhancing relationships, celebrating strengths, acknowledging weaknesses, and actively participating in team experiences and events.'},
                    {'id': 6, 'collaborationName': 'Cooperation', 'collaborationDescription': 'The ability to prioritize the common goal of a group over one\'s personal goals for the benefit of the larger group and be flexible to complete a task being asked of you.'},
                    {'id': 7, 'collaborationName': 'Remote/Virtual Teams', 'collaborationDescription': 'The ability to effectively collaborate and build relationships with team members who are not in the same physical location.'}
                ]
            },
            {
                'character': [
                    {'id': 1, 'characterName': 'Accountability', 'characterDescription': 'The ability to take ownership of responsibilities, meet expectations, take corrective action when needed, and accept the consequences of one\'s actions or decisions.'},
                    {'id': 2, 'characterName': 'Self-Motivation', 'characterDescription': 'The ability to stay driven, focused, and committed to achieving goals and delivering results without the need for constant direction and supervision.'},
                    {'id': 3, 'characterName': 'Trustworthy', 'characterDescription': 'The ability to demonstrate honesty, reliability, and ethical behavior during interactions, and consistently follow through on commitments and promises made to others.'},
                    {'id': 4, 'characterName': 'Tactfulness', 'characterDescription': 'The ability to navigate situations with sensitivity; behaving and communicating in a way that is respectful and considerate of others.'},
                    {'id': 5, 'characterName': 'Reliability', 'characterDescription': 'The ability to consistently produce high-quality work and fulfill commitments to others.'},
                    {'id': 6, 'characterName': 'Personal Integrity', 'characterDescription': 'The ability to consistently act in accordance with a set of values and principles, and be honest and transparent with others.'}
                ]
            },
            {
                'creativity': [
                    {'id': 1, 'creativityName': 'Innovation', 'creativityDescription': 'The ability to generate new ideas and creatively apply them to drive business growth and/or solve problems in a unique and effective way.'},
                    {'id': 2, 'creativityName': 'Creative Thinking', 'creativityDescription': 'The ability to approach problems or tasks in a non-traditional way, and generate new ideas and solutions that can lead to improved outcomes.'},
                    {'id': 3, 'creativityName': 'Visionary', 'creativityDescription': 'The ability to think beyond the present and envision and plan for a future state.'},
                    {'id': 4, 'creativityName': 'Ideation', 'creativityDescription': 'The ability to generate and develop new ideas with the aim of addressing business challenges.'},
                    {'id': 5, 'creativityName': 'Experimentation', 'creativityDescription': 'The ability to appropriately use the iterative process of testing and validating ideas, products, and services.'},
                    {'id': 6, 'creativityName': 'Brainstorming', 'creativityDescription': 'The ability to contribute to group problem-solving with spontaneous contribution of ideas.'}
                ]
            },
            {
                'growthMindset': [
                    {'id': 1, 'growthMindsetName': 'Self-starter', 'growthMindsetDescription': 'The ability to work independently and take initiative to complete tasks without external direction or motivation.'},
                    {'id': 2, 'growthMindsetName': 'Proactivity', 'growthMindsetDescription': 'The ability to take initiative and anticipate potential issues or opportunities before they arise.'},
                    {'id': 3, 'growthMindsetName': 'Curiosity', 'growthMindsetDescription': 'The ability to be eager and open to learning new things, seeking out new information, and asking questions to better understand and solve problems.'},
                    {'id': 4, 'growthMindsetName': 'Resourcefulness', 'growthMindsetDescription': 'The ability to quickly find effective solutions to problems, even in situations where resources may be limited or unclear.'},
                    {'id': 5, 'growthMindsetName': 'Entrepreneurship', 'growthMindsetDescription': 'The ability to identify and pursue business opportunities by taking calculated risks, creating innovative solutions, and effectively managing resources.'},
                    {'id': 6, 'growthMindsetName': 'Action-Oriented', 'growthMindsetDescription': 'The ability to take initiative, set goals, and actively work towards achieving them.'},
                    {'id': 7, 'growthMindsetName': 'Results Focused', 'growthMindsetDescription': 'The ability to meet or exceed specific goals and objectives, and focus on the outcomes rather than the process it takes to get there.'},
                    {'id': 8, 'growthMindsetName': 'Self-Sufficiency', 'growthMindsetDescription': 'The ability to work independently, take ownership of tasks, and complete them with minimal or no supervision or guidance.'}
                ]
            },
            {
                'fortitude': [
                    {'id': 1, 'fortitudeName': 'Resilience', 'fortitudeDescription': 'The ability to respond in the face of adversity in order to successfully recover from unexpected situations and resume or revise a plan to achieve the desired outcome of the original task.'},
                    {'id': 2, 'fortitudeName': 'Motivational Skills', 'fortitudeDescription': 'The ability to use contextually appropriate strategies and tactics to elicit a desired reaction from a group that contributes to achieving the common goals of a group.'},
                    {'id': 3, 'fortitudeName': 'Optimism', 'fortitudeDescription': 'The ability to maintain a positive attitude and focus on the best possible outcomes for events and tasks.'},
                    {'id': 4, 'fortitudeName': 'Tenacity', 'fortitudeDescription': 'The ability to stay focused on the process and have unwavering determination when completing a task. The ability to exhibit passion and persistence in the face of adversity.'},
                    {'id': 5, 'fortitudeName': 'Assertiveness', 'fortitudeDescription': 'The ability to confidently and willingly advocate for oneself while engaging in constructive discourse without being aggressive.'},
                    {'id': 6, 'fortitudeName': 'Self-Discipline', 'fortitudeDescription': 'The ability to regulate one\'s actions and emotions in order to stay committed to achieving a goal and keep oneself accountable for their responsibilities.'},
                    {'id': 7, 'fortitudeName': 'Calmness Under Pressure', 'fortitudeDescription': 'The ability to stay composed and level-headed when faced with challenging or high-pressure situations.'},
                    {'id': 8, 'fortitudeName': 'Self-Confident', 'fortitudeDescription': 'The ability to trust one\'s abilities and present information with poise. The ability to have realistic confidence in one\'s judgment while knowing when to ask for assistance.'}
                ]
            },
            {
                'technicalSkill': [
                    {'id': 1, 'technicalSkillsName': 'Artificial Intelligence', 'technicalSkillsDescription': 'Machine-driven intelligence'},
                    {'id': 2, 'technicalSkillsName': 'Blockchain Development', 'technicalSkillsDescription': 'Decentralized ledger systems'},
                    {'id': 3, 'technicalSkillsName': 'Cloud Computing', 'technicalSkillsDescription': 'Remote data processing'},
                    {'id': 4, 'technicalSkillsName': 'Network Architecture and Design', 'technicalSkillsDescription': 'Designing IT networks'},
                    {'id': 5, 'technicalSkillsName': 'Network Administration', 'technicalSkillsDescription': 'Managing IT networks'},
                    {'id': 6, 'technicalSkillsName': 'Cybersecurity', 'technicalSkillsDescription': 'Protecting digital assets'},
                    {'id': 7, 'technicalSkillsName': 'Mobile App Development', 'technicalSkillsDescription': 'Smartphone app creation'},
                    {'id': 8, 'technicalSkillsName': 'Software Development', 'technicalSkillsDescription': 'Software engineering and design'},
                    {'id': 9, 'technicalSkillsName': 'Machine Learning', 'technicalSkillsDescription': 'Predictive algorithms'},
                    {'id': 10, 'technicalSkillsName': 'SEO/SEM: Search engine optimization', 'technicalSkillsDescription': 'Search engine optimization'},
                    {'id': 11, 'technicalSkillsName': 'UI/UX Design', 'technicalSkillsDescription': 'User experience design'},
                    {'id': 12, 'technicalSkillsName': 'Virtual/Augmented Reality', 'technicalSkillsDescription': 'Immersive and enhanced digital environments'},
                    {'id': 13, 'technicalSkillsName': 'Web Development', 'technicalSkillsDescription': 'Building online platforms'},
                    {'id': 14, 'technicalSkillsName': 'DevOps', 'technicalSkillsDescription': 'Development operations integration'},
                    {'id': 15, 'technicalSkillsName': 'Testing and validation', 'technicalSkillsDescription': 'Testing and validation'},
                    {'id': 16, 'technicalSkillsName': 'Data analysis', 'technicalSkillsDescription': 'Interpreting complex data'},
                    {'id': 17, 'technicalSkillsName': 'Accounting/Bookkeeping', 'technicalSkillsDescription': 'Financial record management'},
                    {'id': 18, 'technicalSkillsName': 'Agile Methodologies', 'technicalSkillsDescription': 'Adaptive project management'},
                    {'id': 19, 'technicalSkillsName': 'Automation Testing', 'technicalSkillsDescription': 'Automated software testing'},
                    {'id': 20, 'technicalSkillsName': 'Business Analysis', 'technicalSkillsDescription': 'Assessing business needs'},
                    {'id': 21, 'technicalSkillsName': 'C++ Programming', 'technicalSkillsDescription': 'System-level programming'},
                    {'id': 22, 'technicalSkillsName': 'Content Creation', 'technicalSkillsDescription': 'Developing digital media'},
                    {'id': 23, 'technicalSkillsName': 'Copywriting', 'technicalSkillsDescription': 'Persuasive writing techniques'},
                    {'id': 24, 'technicalSkillsName': 'Customer Relationship Management (CRM)', 'technicalSkillsDescription': 'Client interaction tools'},
                    {'id': 25, 'technicalSkillsName': 'Customer Relationship Management (CRM) software', 'technicalSkillsDescription': 'Customer relationship management systems'},
                    {'id': 26, 'technicalSkillsName': 'Customer service', 'technicalSkillsDescription': 'Client assistance skills'},
                    {'id': 27, 'technicalSkillsName': 'Data Engineering', 'technicalSkillsDescription': 'Structuring big data'},
                    {'id': 28, 'technicalSkillsName': 'Data Visualization', 'technicalSkillsDescription': 'Graphical data representation'},
                    {'id': 29, 'technicalSkillsName': 'Database Management', 'technicalSkillsDescription': 'Organizing digital information'},
                    {'id': 30, 'technicalSkillsName': 'Digital Marketing', 'technicalSkillsDescription': 'Online advertising strategies'},
                    {'id': 31, 'technicalSkillsName': 'E-commerce Platforms', 'technicalSkillsDescription': 'Online sales solutions'},
                    {'id': 32, 'technicalSkillsName': 'Email Marketing', 'technicalSkillsDescription': 'Targeted email campaigns'},
                    {'id': 33, 'technicalSkillsName': 'Financial Modeling', 'technicalSkillsDescription': 'Economic forecasting tools'},
                    {'id': 34, 'technicalSkillsName': 'Graphic Design', 'technicalSkillsDescription': 'Visual communication design'},
                    {'id': 35, 'technicalSkillsName': 'HTML/CSS', 'technicalSkillsDescription': 'Web page structure'},
                    {'id': 36, 'technicalSkillsName': 'Human Resources Management Systems (HRMS)', 'technicalSkillsDescription': 'Workforce management tools'},
                    {'id': 37, 'technicalSkillsName': 'IT Support/Helpdesk', 'technicalSkillsDescription': 'Technical troubleshooting support'},
                    {'id': 38, 'technicalSkillsName': 'Java Programming', 'technicalSkillsDescription': 'Object-oriented development'},
                    {'id': 39, 'technicalSkillsName': 'JavaScript', 'technicalSkillsDescription': 'Dynamic web scripting'},
                    {'id': 40, 'technicalSkillsName': 'Microsoft Excel', 'technicalSkillsDescription': 'Spreadsheet manipulation'},
                    {'id': 41, 'technicalSkillsName': 'PHP Programming', 'technicalSkillsDescription': 'Server-side scripting language'},
                    {'id': 42, 'technicalSkillsName': 'Project Management', 'technicalSkillsDescription': 'Leading projects efficiently'},
                    {'id': 43, 'technicalSkillsName': 'Python Programming', 'technicalSkillsDescription': 'Scripting in Python'},
                    {'id': 44, 'technicalSkillsName': 'SAP ERP Systems', 'technicalSkillsDescription': 'Enterprise resource planning'},
                    {'id': 45, 'technicalSkillsName': 'Scrum Mastery', 'technicalSkillsDescription': 'Agile team leadership'},
                    {'id': 46, 'technicalSkillsName': 'Social Media Management', 'technicalSkillsDescription': 'Online community engagement'},
                    {'id': 47, 'technicalSkillsName': 'SQL', 'technicalSkillsDescription': 'Database querying language'},
                    {'id': 48, 'technicalSkillsName': 'Statistical Analysis', 'technicalSkillsDescription': 'Analyzing numerical data'},
                    {'id': 49, 'technicalSkillsName': 'Supply Chain Management', 'technicalSkillsDescription': 'Logistics and distribution'},
                    {'id': 50, 'technicalSkillsName': 'Technical Writing', 'technicalSkillsDescription': 'Clear instructional documentation'},
                    {'id': 51, 'technicalSkillsName': 'Video Editing', 'technicalSkillsDescription': 'Multimedia content editing'}
                ]
            }
        ]
    
    async def match_skills_to_job_description(
        self, 
        job_description: Dict, 
        max_tokens: int = 1000,
        temperature: float = 0.0
    ) -> Dict:
        """
        Match relevant skills to a job description
        
        Args:
            job_description: Generated job description dictionary
            max_tokens: Maximum tokens for OpenAI response
            temperature: Temperature for creativity
            
        Returns:
            Dictionary of matched skills by category with proper formatting
        """
        try:
            # Create skill matching prompt
            prompt = self._create_skill_matching_prompt(job_description)
            
            # Call OpenAI API for skill matching
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system", 
                        "content": "You are a helpful assistant specialized in job analysis and skill matching. Respond with a JSON object containing relevant skills in the specified format."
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
            
            # Parse and return matched skills
            matched_skills = json.loads(response.choices[0].message.content)
            
            # Format the skills to match the required structure
            formatted_skills = self._format_skills_response(matched_skills)
            return formatted_skills
            
        except Exception as e:
            logger.error(f"Error matching skills: {str(e)}")
            return self._get_default_skills_match()
    
    def _format_skills_response(self, raw_skills: Dict) -> Dict:
        """Format skills response to match the required structure with Name first, then id"""
        formatted = {}
        
        for category, skills in raw_skills.items():
            if skills and isinstance(skills, list):
                formatted_category = []
                for skill in skills:
                    if isinstance(skill, dict) and 'id' in skill and 'Name' in skill:
                        # Ensure the order is Name first, then id
                        formatted_skill = {
                            "Name": skill['Name'],
                            "id": skill['id']
                        }
                        formatted_category.append(formatted_skill)
                
                if formatted_category:
                    formatted[category] = formatted_category
        
        return formatted
    
    def _create_skill_matching_prompt(self, job_description: Dict) -> str:
        """Create a prompt for skill matching"""
        
        prompt = f'''
You are an AI assistant specialized in analyzing job postings and identifying relevant skills. Your task is to examine a job description and determine which skills from a predefined list are most relevant to the position.

Job Description:
{json.dumps(job_description, indent=2)}

Available Skills Database:
{json.dumps(self.overall_skills, indent=2)}

Instructions:
1. Analyze the job description, including the job title, description, key responsibilities, required skills, and preferred skills.
2. Compare the job details with the skills listed in the Available Skills Database.
3. Identify which skills from the database are most relevant based on the job requirements and responsibilities.
4. Create a JSON response containing the relevant skill names and their associated categories.

For each relevant skill category, include the skills in this structure:
{{
   "category_name": [{{"Name": "Skill Name", "id": skill_id}}]
}}

Categories available:
- technicalSkill: Technical and hard skills
- communication: Communication and interpersonal skills  
- leadership: Leadership and management skills
- criticalThinking: Analytical and problem-solving skills
- collaboration: Teamwork and cooperation skills
- creativity: Innovation and creative thinking skills
- growthMindset: Learning and development mindset skills
- metacognition: Self-awareness and planning skills
- character: Personal character traits and values
- fortitude: Mental strength and resilience skills

Guidelines:
- Only include skills that are directly relevant to the job requirements
- Match skills based on the specific technologies, tools, and competencies mentioned
- Consider both explicit mentions and implied requirements
- Prioritize skills that align with the key responsibilities
- Include 3-8 skills per category (only include categories with relevant skills)
- Use the exact skill names from the database
- For technical skills, use "technicalSkillsName" field value as the Name
- For other categories, use the appropriate name field (e.g., "collaborationName", "creativityName", "characterName", "fortitudeName", etc.)

Response Format:
{{
   "technicalSkill": [{{"Name": "Skill Name", "id": 1}}, ...],
   "communication": [{{"Name": "Skill Name", "id": 2}}, ...],
   "leadership": [{{"Name": "Skill Name", "id": 3}}, ...],
   "criticalThinking": [{{"Name": "Skill Name", "id": 4}}, ...],
   "collaboration": [{{"Name": "Skill Name", "id": 5}}, ...],
   "creativity": [{{"Name": "Skill Name", "id": 6}}, ...],
   "growthMindset": [{{"Name": "Skill Name", "id": 7}}, ...],
   "metacognition": [{{"Name": "Skill Name", "id": 8}}, ...],
   "character": [{{"Name": "Skill Name", "id": 9}}, ...],
   "fortitude": [{{"Name": "Skill Name", "id": 10}}, ...]
}}

Important: Only include categories that have relevant skills. Use the exact skill names and IDs from the database. Make sure "Name" comes before "id" in each skill object.
'''
        
        return prompt
    
    def _get_default_skills_match(self) -> Dict:
        """Return default skills when matching fails"""
        return {
            "technicalSkill": [
                {"Name": "Software Development", "id": 8},
                {"Name": "Data analysis", "id": 16}
            ],
            "communication": [
                {"Name": "Verbal Communication", "id": 1},
                {"Name": "Written Communication", "id": 2}
            ],
            "criticalThinking": [
                {"Name": "Problem Solving", "id": 1},
                {"Name": "Critical Thinking", "id": 5}
            ],
            "collaboration": [
                {"Name": "Teamwork/Team Oriented", "id": 3}
            ],
            "character": [
                {"Name": "Accountability", "id": 1},
                {"Name": "Reliability", "id": 5}
            ],
            "fortitude": [
                {"Name": "Resilience", "id": 1}
            ]
        } 