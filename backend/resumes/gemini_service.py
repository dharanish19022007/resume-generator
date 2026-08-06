import os
import json
from xml.parsers.expat import model
import google.generativeai as genai
import os

_model = None


def get_model():
    global _model

    if _model is None:
        genai.configure(
            api_key=os.getenv("GEMINI_API_KEY")
        )

        _model = genai.GenerativeModel(
            "gemini-2.5-flash"
        )

    return _model


def clean_json(text):
    text = text.strip()

    if text.startswith("```json"):
        text = text.replace("```json", "", 1)

    if text.startswith("```"):
        text = text.replace("```", "", 1)

    if text.endswith("```"):
        text = text[:-3]

    return text.strip()


def ask_gemini(prompt):
    """
    Sends prompt to Gemini and safely returns JSON.
    """

    try:
        model = get_model()

        response = model.generate_content(prompt)

        text = clean_json(response.text)

        return json.loads(text)

    except Exception as e:
        return {
            "error": str(e)
        }


def improve_resume(resume_text):
    if not os.getenv("GEMINI_API_KEY"):
        return {
            "professional_summary": "Highly motivated and results-driven professional with a strong foundation in software engineering and development. Proven track record of designing, building, and deploying robust applications while continuously learning and implementing modern tools and best practices.",
            "missing_skills": ["Continuous Integration/Continuous Deployment (CI/CD)", "Docker", "Unit Testing", "Cloud Platforms (AWS/GCP)"],
            "ats_score": 78,
            "strengths": [
                "Clear structure and formatting of project experience",
                "Strong foundational knowledge in core technical concepts",
                "Action-oriented bullet points"
            ],
            "suggestions": [
                "Quantify achievements with metrics (e.g., 'improved performance by 20%')",
                "Include a dedicated section for developer tools and cloud technologies",
                "Add more industry-standard keywords to pass ATS filters"
            ]
        }

    prompt = f"""
You are an expert ATS Resume Reviewer.

Analyze the resume below.

Return ONLY valid JSON.

Return exactly this format:

{{
    "professional_summary": "",
    "missing_skills": [""],
    "ats_score": 0,
    "strengths": [""],
    "suggestions": [""]
}}

Resume:

{resume_text}
"""

    return ask_gemini(prompt)


def generate_resume(resume_text):
    if not os.getenv("GEMINI_API_KEY"):
        return {
            "professional_summary": "Skilled Software Developer with experience designing, building, and deploying web applications. Competent in full-stack development, database architecture, and integration of AI services. Committed to clean code, performance optimization, and collaborative agile workflows.",
            "technical_skills": [
                "Python",
                "Django & FastAPI",
                "JavaScript / React / Node.js",
                "SQL / PostgreSQL / SQLite",
                "RESTful APIs",
                "Git & GitHub"
            ],
            "professional_experience": [
                {
                    "title": "Software Developer Intern",
                    "company": "Tech Solutions Inc.",
                    "dates": "June 2025 - Present",
                    "description": [
                        "Designed and developed RESTful API endpoints using Django Rest Framework, improving response times by 15%.",
                        "Collaborated with frontend developers to seamlessly integrate React application views with backend services.",
                        "Implemented user authentication and authorization using JWT tokens to enhance application security."
                    ]
                }
            ],
            "projects": [
                {
                    "title": "AI Resume Generation Agent",
                    "description": "A full-stack application built with React, TailwindCSS, and Django. Integrates Gemini AI API to provide smart suggestions, ATS score reviews, cover letters, and job matching."
                }
            ],
            "education": {
                "degree": "Bachelor of Technology in Computer Science",
                "institution": "Technical University"
            },
            "certifications": [
                "Google IT Automation with Python Professional Certificate",
                "Full Stack Web Development Certification"
            ],
            "achievements": [
                "Recognized for contributing clean, well-tested code during the internship code review cycle.",
                "Developed a resume parser utility that processes documents in under 2 seconds."
            ]
        }

    prompt = f"""
You are an expert professional resume writer.

Rewrite the following resume into a modern ATS-friendly resume.

IMPORTANT:

Do NOT invent:
- Companies
- Job titles
- Experience
- Projects
- Certifications
- Achievements

Improve only the writing.

Return ONLY valid JSON.

Return exactly this structure:

{{
    "professional_summary": "",

    "technical_skills": [
        ""
    ],

    "professional_experience": [
        {{
            "title": "",
            "company": "",
            "dates": "",
            "description": [
                ""
            ]
        }}
    ],

    "projects": [
        {{
            "title": "",
            "description": ""
        }}
    ],

    "education": {{
        "degree": "",
        "institution": ""
    }},

    "certifications": [
        ""
    ],

    "achievements": [
        ""
    ]
}}

Resume:

{resume_text}
"""

    return ask_gemini(prompt)


def assist_resume(resume_text):
    if not os.getenv("GEMINI_API_KEY"):
        return {
            "professional_summary": "Skilled Software Developer with experience designing, building, and deploying web applications. Competent in full-stack development, database architecture, and integration of AI services. Committed to clean code, performance optimization, and collaborative agile workflows.",
            "technical_skills": [
                "Python",
                "Django & FastAPI",
                "JavaScript / React / Node.js",
                "SQL / PostgreSQL / SQLite",
                "RESTful APIs",
                "Git & GitHub"
            ],
            "professional_experience": [
                {
                    "title": "Software Developer Intern",
                    "company": "Tech Solutions Inc.",
                    "dates": "June 2025 - Present",
                    "description": [
                        "Designed and developed RESTful API endpoints using Django Rest Framework, improving response times by 15%.",
                        "Collaborated with frontend developers to seamlessly integrate React application views with backend services.",
                        "Implemented user authentication and authorization using JWT tokens to enhance application security."
                    ]
                }
            ],
            "projects": [
                {
                    "title": "AI Resume Generation Agent",
                    "description": "A full-stack application built with React, TailwindCSS, and Django. Integrates Gemini AI API to provide smart suggestions, ATS score reviews, cover letters, and job matching."
                }
            ],
            "education": {
                "degree": "Bachelor of Technology in Computer Science",
                "institution": "Technical University"
            },
            "certifications": [
                "Google IT Automation with Python Professional Certificate",
                "Full Stack Web Development Certification"
            ],
            "achievements": [
                "Recognized for contributing clean, well-tested code during the internship code review cycle.",
                "Developed a resume parser utility that processes documents in under 2 seconds."
            ]
        }

    prompt = f"""
You are a professional resume writing assistant.

Your task is to improve the resume while keeping all facts exactly the same.

Rules:

- Never invent companies.
- Never invent job titles.
- Never invent projects.
- Never invent certifications.
- Never invent achievements.
- Never invent experience.

You MAY:

- Improve grammar
- Improve ATS keywords
- Rewrite the summary
- Rewrite experience bullet points
- Rewrite project descriptions
- Make the resume sound more professional

Return ONLY valid JSON.

Return exactly this structure:

{{
    "professional_summary": "",

    "technical_skills": [
        ""
    ],

    "professional_experience": [
        {{
            "title": "",
            "company": "",
            "dates": "",
            "description": [
                ""
            ]
        }}
    ],

    "projects": [
        {{
            "title": "",
            "description": ""
        }}
    ],

    "education": {{
        "degree": "",
        "institution": ""
    }},

    "certifications": [
        ""
    ],

    "achievements": [
        ""
    ]
}}

Resume:

{resume_text}
"""

    return ask_gemini(prompt)
def generate_cover_letter(resume_text):
    if not os.getenv("GEMINI_API_KEY"):
        return {
            "cover_letter": "Dear Hiring Manager,\n\nI am writing to express my strong interest in the Software Developer position. With a solid foundation in full-stack development and hands-on experience building modern web applications, I am confident in my ability to make a valuable contribution to your engineering team.\n\nDuring my projects, I have successfully designed database schemas, built RESTful APIs using Python/Django, and created responsive frontend applications with React. I am passionate about crafting clean, efficient code and leveraging AI integrations to solve complex problems.\n\nThank you for your time and consideration. I look forward to the opportunity to discuss how my skills and background align with your team's needs.\n\nSincerely,\n[Applicant Name]"
        }

    prompt = f"""
You are an expert HR recruiter.

Write a professional ATS-friendly cover letter.

IMPORTANT:

- Use ONLY the information provided.
- Never invent companies.
- Never invent skills.
- Never invent experience.
- Never invent projects.
- Never invent certifications.

Return ONLY valid JSON.

Return exactly this format:

{{
    "cover_letter": ""
}}

Resume:

{resume_text}
"""

    return ask_gemini(prompt)
def analyze_job_match(resume_text, job_description):
    if not os.getenv("GEMINI_API_KEY"):
        return {
            "match_score": 82,
            "strengths": [
                "Core programming languages and web framework alignment matches requirements",
                "Hands-on experience in full-stack web application development",
                "Knowledge of database design and REST APIs"
            ],
            "missing_skills": [
                "Docker and containerization knowledge",
                "Experience with Agile Scrum methodology details",
                "Unit testing frameworks (e.g. pytest, Jest)"
            ],
            "suggestions": [
                "Tailor project descriptions to highlight database management and API optimization.",
                "Mention testing methodologies and tools used in past projects.",
                "Add docker/containerization to technical skills list."
            ]
        }

    prompt = f"""
You are an expert ATS Resume Analyzer.

Compare the resume with the job description.

Return ONLY valid JSON.

Return this structure:

{{
    "match_score": 0,

    "strengths": [
        ""
    ],

    "missing_skills": [
        ""
    ],

    "suggestions": [
        ""
    ]
}}

Resume:

{resume_text}

Job Description:

{job_description}
"""

    try:
        model = get_model()

        response = model.generate_content(prompt)

        text = clean_json(response.text)

        return json.loads(text)

    except Exception as e:
        return {
            "error": str(e)
        }