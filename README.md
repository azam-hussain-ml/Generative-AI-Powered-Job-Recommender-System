<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:080808,35:241044,70:5421A8,100:8B5CF6&height=190&section=header&text=%F0%9F%9A%80%20GENERATIVE%20AI-POWERED%20JOB%20RECOMMENDER%20SYSTEM&fontSize=34&fontColor=FFFFFF&fontAlignY=40&desc=AI%20%7C%20MACHINE%20LEARNING%20%7C%20SOFTWARE%20ENGINEERING&descSize=13&descAlignY=62" width="100%" />

[![GitHub](https://img.shields.io/badge/Author-Azam_Hussain-8B5CF6?style=for-the-badge&logo=github&logoColor=white)](https://github.com/azam-hussain-ml)
[![Portfolio](https://img.shields.io/badge/Portfolio-Visit-6D28D9?style=for-the-badge&logo=vercel&logoColor=white)](https://azam-portfolio-pi.vercel.app)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/azam-hussain-681695325/)

</div>

---

# 🚀 Generative AI-Powered Job Recommender System

An intelligent AI-powered career assistant that analyzes resumes, identifies skill gaps, generates personalized career roadmaps, and recommends relevant LinkedIn jobs based on a candidate's profile.

Built using **OpenAI GPT-4o**, **Streamlit**, **PyMuPDF**, and **Apify LinkedIn Job Scraper**.

---

## 📌 Overview

Finding the right job is often challenging because candidates don't always know:

- How strong their resume is
- Which skills they are missing
- What career path they should follow
- Which jobs match their profile

This project solves these problems using **Generative AI** and **Job Intelligence**.

Users upload their resume and instantly receive:

✅ Resume Summary

✅ Skill Gap Analysis

✅ Personalized Career Roadmap

✅ AI-Based Job Search Keywords

✅ LinkedIn Job Recommendations

---

## ✨ Key Features

### 📄 Resume Parsing

- Upload PDF resumes
- Extract resume text using PyMuPDF
- Process resumes instantly

### 🤖 AI Resume Analysis

Using GPT-4o, the system:

- Summarizes skills, education, and experience
- Highlights strengths
- Generates professional profile insights

### 🛠 Skill Gap Detection

The AI identifies:

- Missing technical skills
- Recommended certifications
- Areas for career improvement

### 🚀 Career Roadmap Generation

Provides:

- Skills to learn next
- Industry-relevant certifications
- Future growth recommendations
- Career advancement strategy

### 🎯 Smart Job Keyword Extraction

AI automatically extracts:

- Relevant job titles
- Search keywords
- Career-aligned opportunities

### 💼 LinkedIn Job Recommendation Engine

Fetches real jobs from LinkedIn including:

- Job Title
- Company Name
- Location
- Posting Date
- Direct Job Link

---

## 🏗️ System Workflow

```text
Resume Upload (PDF)
          │
          ▼
Text Extraction (PyMuPDF)
          │
          ▼
GPT-4o Resume Analysis
          │
          ├── Resume Summary
          │
          ├── Skill Gap Analysis
          │
          └── Career Roadmap
          │
          ▼
Keyword Extraction
          │
          ▼
LinkedIn Job Search
          │
          ▼
Personalized Job Recommendations
```

---

## 🧰 Tech Stack

### Frontend

- Streamlit

### AI Layer

- OpenAI GPT-4o

### Resume Processing

- PyMuPDF

### Job Search Integration

- Apify LinkedIn Job Scraper

### Environment Management

- Python Dotenv

### Programming Language

- Python

---

## 📂 Project Structure

```bash
Generative-AI-Powered-Job-Recommender-System/
│
├── app.py
│
├── src/
│   ├── helper.py
│   └── job_api.py
│
├── .env
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation Guide

### 1️⃣ Clone Repository

```bash
git clone https://github.com/azam-hussain-ml/Generative-AI-Powered-Job-Recommender-System.git

cd generative-ai-powered-job-recommender-system
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv .venv
```

### 3️⃣ Activate Environment

Windows:

```bash
.venv\Scripts\activate
```

Linux/Mac:

```bash
source .venv/bin/activate
```

### 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 📦 Requirements

```txt
streamlit
openai
pymupdf
python-dotenv
apify-client
```

---

## 🔑 Environment Variables

Create a `.env` file in the root directory:

```env
OPENAI_API_KEY=your_openai_api_key

APIFY_API_TOKEN=your_apify_api_token
```

---

## ▶️ Run Application

```bash
streamlit run app.py
```

The application will start on:

```text
http://localhost:8501
```

---

## 📸 Application Features

### Resume Summary

AI-generated professional summary based on uploaded resume.

### Skill Gap Analysis

Identifies:

- Missing technical skills
- Recommended certifications
- Areas for improvement

### Career Roadmap

Provides a personalized roadmap to:

- Improve employability
- Learn new technologies
- Advance career growth

### LinkedIn Job Matching

Automatically recommends jobs aligned with:

- Skills
- Experience
- Career goals

---

## 🎯 Real-World Use Cases

This system can be used by:

- Students
- Fresh Graduates
- Job Seekers
- Career Switchers
- AI/ML Professionals
- Recruiters

---

## 💡 Skills Demonstrated

This project demonstrates expertise in:

- Generative AI
- Large Language Models (LLMs)
- Prompt Engineering
- OpenAI API Integration
- Resume Intelligence Systems
- LinkedIn Job Scraping
- API Integration
- Python Development
- Streamlit Application Development
- End-to-End AI Product Development

---

## 🔮 Future Enhancements

Planned improvements include:

- ATS Resume Score
- Resume Optimization Suggestions
- AI Cover Letter Generator
- Interview Question Generator
- Multi-Platform Job Search
- RAG-Based Career Advisor
- MCP Integration
- Agentic AI Workflow
- Personalized Learning Recommendations

---

## 👨‍💻 Author

### Azam Hussain

AI / Machine Learning Engineer

Passionate about:

- Generative AI
- Agentic AI
- MCP
- LLM Applications
- Machine Learning
- AI Product Development

---

## ⭐ Support

If you found this project useful:

⭐ Star the repository

🍴 Fork the project

📢 Share feedback and suggestions

---

## 📜 License

This project is licensed under the MIT License.
