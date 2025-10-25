# Enhanced Job Description Generation API

A sophisticated Flask/Quart-based API that generates personalized job descriptions by researching company information and matching the company's tone, style, and brand voice. This creates authentic, engaging job postings that reflect each organization's unique culture and values.

## 🌟 Features

- **Company Research**: Uses SerpAPI to gather real company information including culture, values, and brand voice
- **Personalized Content**: Generates job descriptions that match company tone and style
- **Intelligent Skill Matching**: Automatically matches relevant skills from a comprehensive database
- **Industry-Aware**: Adapts content based on industry context
- **Professional Architecture**: Clean, modular code structure with proper error handling

## 🏗️ Architecture

```
├── app.py                          # Main application entry point
├── config.py                       # Configuration management
├── requirements.txt                # Python dependencies
├── services/                       # Business logic services
│   ├── __init__.py
│   ├── company_research_service.py # SerpAPI integration for company research
│   ├── job_description_service.py  # OpenAI integration for job generation
│   └── skill_matching_service.py   # Skill matching and categorization
└── README.md                       # This file
```

## 🚀 Quick Start

### 1. Environment Setup

Create a `.env` file in the project root:

```env
# OpenAI API Configuration
OPENAI_API_KEY=your_openai_api_key_here

# SerpAPI Configuration  
SERPAPI_KEY=your_serpapi_key_here

# Application Configuration
FLASK_ENV=development
FLASK_DEBUG=True
FLASK_HOST=127.0.0.1
FLASK_PORT=5000
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Get API Keys

- **OpenAI API Key**: Get from [OpenAI Platform](https://platform.openai.com/api-keys)
- **SerpAPI Key**: Get from [SerpAPI](https://serpapi.com/dashboard)

### 4. Run the Application

```bash
python app.py
```

The server will start at `http://127.0.0.1:5000`

## 📡 API Endpoints

### Health Check
```
GET /health
```
Returns server status and version information.

### Generate Job Description (Main Endpoint)
```
GET /generate-job-description
```

**Parameters:**
- `job_title` (required): The job title/description to generate
- `company_name` (optional): Company name for personalization  
- `industry` (optional): Industry sector for context

**Example Request:**
```
GET /generate-job-description?job_title=Senior Frontend Developer&company_name=Netflix&industry=technology
```

### Research Company
```
GET /research-company
```

**Parameters:**
- `company_name` (required): Name of the company to research
- `industry` (optional): Industry context for better results

**Example Request:**
```
GET /research-company?company_name=Spotify&industry=technology
```

## 🔧 Postman Usage

### Method 1: With Company Personalization

1. **Method:** GET
2. **URL:** `http://127.0.0.1:5000/generate-job-description`
3. **Params:**
   - `job_title`: `Senior Data Scientist with 5 years experience in machine learning`
   - `company_name`: `Google`
   - `industry`: `technology`

### Method 2: Generic Job Description

1. **Method:** GET  
2. **URL:** `http://127.0.0.1:5000/generate-job-description`
3. **Params:**
   - `job_title`: `Marketing Manager for SaaS company`

### Method 3: Company Research Only

1. **Method:** GET
2. **URL:** `http://127.0.0.1:5000/research-company`
3. **Params:**
   - `company_name`: `Airbnb`
   - `industry`: `technology`

## 📋 Example Response

```json
{
  "success": true,
  "data": {
    "job_description": {
      "Job Title": "Senior Data Scientist",
      "Job Description": "Join Google's mission to organize the world's information...",
      "Qualifications": [
        "Master's degree in Computer Science, Statistics, or related field",
        "5+ years of experience in machine learning and data science"
      ],
      "Required Skills": [
        "Python Programming",
        "Machine Learning",
        "Statistical Analysis",
        "TensorFlow/PyTorch"
      ],
      "Preferred Skills": [
        "Google Cloud Platform",
        "Big Data Technologies",
        "Research Publications"
      ],
      "Key Responsibilities": [
        "Develop and deploy machine learning models at scale",
        "Collaborate with cross-functional teams..."
      ],
      "company_context": {
        "company_name": "Google",
        "industry": "technology",
        "tone_applied": "innovative",
        "values_reflected": ["Innovation", "Excellence", "Collaboration"]
      }
    },
    "matched_skills": {
      "technicalSkill": [
        {"id": 35, "Name": "Python Programming"},
        {"id": 9, "Name": "Machine Learning"}
      ],
      "criticalThinking": [
        {"id": 1, "Name": "Problem Solving"},
        {"id": 7, "Name": "Analytical Thinking"}
      ]
    },
    "company_research": {
      "company_name": "Google",
      "industry": "technology",
      "tone_applied": "innovative",
      "values_identified": ["Innovation", "Excellence", "Collaboration"],
      "culture_traits": ["Innovative", "Collaborative", "Fast Paced"]
    }
  },
  "metadata": {
    "request_id": "job_1234567890",
    "processing_steps": [
      "Company research completed",
      "Personalized job description generated",
      "Skills matched and categorized"
    ]
  }
}
```

## 🎯 Key Benefits

### For Employers
- **Authentic Brand Voice**: Job descriptions reflect your company's actual tone and culture
- **Increased Applicant Interest**: Personalized content feels genuine and engaging
- **Industry-Specific**: Content adapts to your sector's terminology and expectations
- **Time-Saving**: Automated research and generation process

### For Developers  
- **Modular Architecture**: Clean separation of concerns with service-based design
- **Extensible**: Easy to add new features or modify existing ones
- **Error Handling**: Comprehensive error handling and logging
- **API-First**: RESTful design with clear documentation

## 🛠️ Technical Details

### Technologies Used
- **Framework**: Quart (async Flask)
- **AI/ML**: OpenAI GPT-4o-mini
- **Research**: SerpAPI for company information
- **Environment**: Python-decouple for configuration
- **CORS**: Quart-CORS for cross-origin requests

### Services Architecture

1. **CompanyResearchService**: Handles SerpAPI integration and company analysis
2. **JobDescriptionService**: Manages OpenAI interactions for content generation  
3. **SkillMatchingService**: Processes skill matching and categorization

### Configuration Management
- Environment-based configuration
- Validation for required settings
- Flexible deployment options

## 🔒 Security Considerations

- API keys stored in environment variables
- Input validation and sanitization
- Rate limiting recommended for production
- CORS configuration for security

## 🚀 Production Deployment

For production deployment:

1. Set `FLASK_ENV=production`
2. Configure proper logging
3. Add rate limiting
4. Use a production ASGI server
5. Set up monitoring and health checks

## 📝 Error Handling

The API provides comprehensive error responses:

```json
{
  "success": false,
  "error": {
    "message": "Failed to generate job description",
    "details": "API key validation failed",
    "suggestion": "Please check your OpenAI API key configuration"
  }
}
```

## 🤝 Contributing

This codebase is designed for extensibility. To add new features:

1. Create new services in the `services/` directory
2. Add configuration options to `config.py`
3. Update the main application in `app.py`
4. Add appropriate error handling and logging

---

**Note**: Make sure to keep your API keys secure and never commit them to version control. Use environment variables or secure key management systems in production. 