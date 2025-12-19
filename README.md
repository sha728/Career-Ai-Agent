# 🧠 Career AI Agent

An AI-powered career intelligence system that analyzes resumes and GitHub profiles to generate personalized learning roadmaps, role recommendations, and skill improvement strategies.

---

## 🚀 Features

- 📄 **Resume Parsing & Skill Extraction**
  - Automatically extracts skills, education, and GitHub username from resumes (PDF).
  - Normalizes skills using semantic embeddings.

- 🐙 **GitHub Intelligence**
  - Analyzes public GitHub profiles using the GitHub REST API.
  - Evaluates repository count, language usage, contribution activity, and inferred skills.
  - Graceful fallback handling for missing users or API limits.

- 🎯 **Role-Aware Career Roadmap**
  - Infers a target role based on skills and background.
  - Generates a priority-driven learning roadmap based on:
    - Skill confidence
    - GitHub activity level
    - Role relevance

- 🤖 **AI Career Mentor**
  - Uses LLM-based reasoning to explain roadmap decisions in a personalized, human-readable way.

- 🖥️ **Interactive Streamlit UI**
  - Clean dashboard with dynamic metrics, skill chips, and roadmap cards.
  - Session memory with automatic reset on new resume upload.

---

## 🛠 Tech Stack

- **Programming:** Python  
- **Frameworks & Libraries:** Streamlit, Pandas, Scikit-learn  
- **NLP & AI:** Sentence Transformers, LLM-based explanation layer  
- **APIs:** GitHub REST API  
- **Other:** Git, GitHub, JSON-based session memory  

---

## 📂 Project Structure

# 🧠 Career AI Agent

An AI-powered career intelligence system that analyzes resumes and GitHub profiles to generate personalized learning roadmaps, role recommendations, and skill improvement strategies.

---

## 🚀 Features

- 📄 **Resume Parsing & Skill Extraction**
  - Automatically extracts skills, education, and GitHub username from resumes (PDF).
  - Normalizes skills using semantic embeddings.

- 🐙 **GitHub Intelligence**
  - Analyzes public GitHub profiles using the GitHub REST API.
  - Evaluates repository count, language usage, contribution activity, and inferred skills.
  - Graceful fallback handling for missing users or API limits.

- 🎯 **Role-Aware Career Roadmap**
  - Infers a target role based on skills and background.
  - Generates a priority-driven learning roadmap based on:
    - Skill confidence
    - GitHub activity level
    - Role relevance

- 🤖 **AI Career Mentor**
  - Uses LLM-based reasoning to explain roadmap decisions in a personalized, human-readable way.

- 🖥️ **Interactive Streamlit UI**
  - Clean dashboard with dynamic metrics, skill chips, and roadmap cards.
  - Session memory with automatic reset on new resume upload.

---

## 🛠 Tech Stack

- **Programming:** Python  
- **Frameworks & Libraries:** Streamlit, Pandas, Scikit-learn  
- **NLP & AI:** Sentence Transformers, LLM-based explanation layer  
- **APIs:** GitHub REST API  
- **Other:** Git, GitHub, JSON-based session memory  

---

## 📂 Project Structure

# 🧠 Career AI Agent

An AI-powered career intelligence system that analyzes resumes and GitHub profiles to generate personalized learning roadmaps, role recommendations, and skill improvement strategies.

---

## 🚀 Features

- 📄 **Resume Parsing & Skill Extraction**
  - Automatically extracts skills, education, and GitHub username from resumes (PDF).
  - Normalizes skills using semantic embeddings.

- 🐙 **GitHub Intelligence**
  - Analyzes public GitHub profiles using the GitHub REST API.
  - Evaluates repository count, language usage, contribution activity, and inferred skills.
  - Graceful fallback handling for missing users or API limits.

- 🎯 **Role-Aware Career Roadmap**
  - Infers a target role based on skills and background.
  - Generates a priority-driven learning roadmap based on:
    - Skill confidence
    - GitHub activity level
    - Role relevance

- 🤖 **AI Career Mentor**
  - Uses LLM-based reasoning to explain roadmap decisions in a personalized, human-readable way.

- 🖥️ **Interactive Streamlit UI**
  - Clean dashboard with dynamic metrics, skill chips, and roadmap cards.
  - Session memory with automatic reset on new resume upload.

---

## 🛠 Tech Stack

- **Programming:** Python  
- **Frameworks & Libraries:** Streamlit, Pandas, Scikit-learn  
- **NLP & AI:** Sentence Transformers, LLM-based explanation layer  
- **APIs:** GitHub REST API  
- **Other:** Git, GitHub, JSON-based session memory  

---

## 📂 Project Structure

career-ai-agent/
│
├── app/
│ ├── agent.py
│ ├── ui.py
│ ├── recommender.py
│ └── llm_explainer.py
│
├── modules/
│ ├── resume_parser.py
│ ├── github_analyzer.py
│ └── embeddings.py
│
├── memory/
│ └── memory.json
│
├── data/
│ └── resumes/
│
├── requirements.txt
└── README.md

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/<your-username>/career-ai-agent.git
cd career-ai-agent
```
### 2️⃣ Install Dependencies
pip install -r requirements.txt

### 3) Set Githun Token

export GITHUB_TOKEN=your_token_here   # Linux / macOS
setx GITHUB_TOKEN your_token_here     # Windows

### 4️⃣ Run the Application

streamlit run app/ui.py


📈 Use Cases

Students planning career transitions

Early professionals identifying skill gaps

Resume-based personalized learning recommendations

AI-driven career mentoring systems

🔮 Future Enhancements

LinkedIn profile integration

Skill trend analysis using market data

Deployment on cloud (AWS / GCP)

Multi-resume comparison

👤 Author

Shaik Shahid Hussain
📧 shahussain891@gmail.com
