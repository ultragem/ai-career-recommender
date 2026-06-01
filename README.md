# 🎯 AI-Powered Career Recommendation System

An intelligent career recommendation system that uses Natural Language Processing and 
semantic similarity to match users with suitable career paths based on their interests, 
skills, education, and goals.

---

## 📌 Project Overview

This system was developed as a Final Year Project to demonstrate the application of 
AI and NLP techniques in career guidance. Users provide information about themselves 
in natural language, and the system analyses their profile to recommend the most 
suitable career paths — complete with AI-generated personalised explanations.

---

## ✨ Features

- 🔍 NLP-powered text processing using spaCy and NLTK
- 🧠 Semantic similarity matching using Sentence Transformers
- 🎯 Ranks careers by match score (percentage)
- 💬 Personalised AI explanations via Anthropic Claude API
- 🖥️ Clean interactive web interface built with Streamlit
- ⚡ Cached embeddings for fast repeated queries

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.10+ |
| Frontend | Streamlit |
| NLP | spaCy, NLTK |
| Embeddings | Sentence Transformers (all-MiniLM-L6-v2) |
| Similarity | scikit-learn (Cosine Similarity) |
| AI Explanations | Anthropic Claude API |
| Data | JSON, Pickle |

---

## 📁 Project Structure
<pre>
ai-career-recommender/
├── app/
│   ├── init.py
│   ├── main.py              # Streamlit UI
│   ├── recommender.py       # Matching engine
│   ├── nlp_processor.py     # NLP pipeline
│   └── explainer.py         # Claude API integration
├── data/
│   └── careers.json         # Career knowledge base (25 careers)
├── models/                  # Auto-generated embedding cache
├── requirements.txt
├── launch.bat
└── README.md
</pre>
---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/ultragem/ai-career-recommender.git
cd ai-career-recommender
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Download spaCy language model
```bash
python -m spacy download en_core_web_sm
```

### 4. Run the app
```bash
streamlit run app/main.py
```

Or on Windows, simply double-click `launch.bat`

---

## 🔑 Anthropic API Key (Optional)

The system works without an API key — it will return career matches with scores.  
To enable personalised AI explanations, enter your Anthropic API key in the input 
field on the app interface.

Get your API key at: https://console.anthropic.com

---

## 💡 How It Works

1. User fills in their interests, skills, education and career goals
2. Text is cleaned and processed through the NLP pipeline
3. User profile is encoded into a semantic vector
4. Vector is compared against 25 pre-embedded career profiles
5. Careers are ranked by cosine similarity score
6. Claude AI generates a personalised explanation for each match
7. Results are displayed with scores, descriptions and recommendations

---

## 📊 Career Knowledge Base

The system covers 25 career categories including:

`Software Engineer` `Data Scientist` `Medical Doctor` `Lawyer` `Architect`
`Graphic Designer` `Civil Engineer` `Teacher` `Accountant` `Psychologist`
`Marketing Manager` `Nurse` `Journalist` `Financial Analyst` `Pharmacist`
`Environmental Scientist` `UX/UI Designer` `Entrepreneur` `Cybersecurity Analyst`
`Social Worker` `Biomedical Engineer` `Content Creator` `Economist` `HR Manager`
`AI Engineer`

---

## ⚠️ Limitations

- Career knowledge base is limited to 25 general career categories
- No real-time integration with job portals or labour market data
- System is a prototype and not intended for production deployment
- Recommendations are based on semantic similarity, not verified assessments

---

## 📚 References

- Jurafsky, D. & Martin, J.H. (2023). *Speech and Language Processing*
- Reimers, N. & Gurevych, I. (2019). *Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks*
- Anthropic (2024). *Claude API Documentation*
- spaCy (2024). *Industrial-strength NLP*

---

## 👤 Author

Developed by Gwam Chukwuebuka Moses  

---

## 📄 License

This project is for academic purposes only.