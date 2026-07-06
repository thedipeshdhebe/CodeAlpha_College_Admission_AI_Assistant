# 🎓 College Admission AI Assistant

An AI-powered FAQ chatbot that helps students quickly find answers to common college admission queries using Natural Language Processing (NLP) and Semantic Search.

---

## 📌 Overview

The College Admission AI Assistant is designed to answer frequently asked questions related to college admissions, eligibility, fees, hostel, scholarships, placements, academics, and campus facilities.

Instead of relying on exact keyword matching, the chatbot uses semantic similarity to understand the meaning of the user's question and provide the most relevant answer.

---

## ✨ Features

- 🤖 AI-powered FAQ chatbot
- 🧠 Semantic search using Sentence Transformers (MiniLM)
- 💬 WhatsApp-style chat interface
- 🌙 Modern dark theme
- 📚 180+ FAQ knowledge base
- 🏠 Covers multiple categories:
  - Admissions
  - Eligibility
  - Fees
  - Hostel
  - Documents
  - Scholarships
  - Placements
  - Academics
  - Campus Life
  - International Students
  - Technical Support
- ⚡ Fast response time
- 📱 Responsive Streamlit interface

---

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Sentence Transformers
- PyTorch
- Scikit-Learn
- Cosine Similarity

---

## 📂 Project Structure

```
CodeAlpha_Chatbot_FAQ/
│
├── app.py
├── chatbot.py
├── faq.csv
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/College-Admission-AI-Assistant.git
```

### 2. Go to the project folder

```bash
cd College-Admission-AI-Assistant
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate it

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

---

## 💬 Sample Questions

- What is the admission process?
- Can I apply online?
- Can diploma holders apply?
- How much are the tuition fees?
- Can I choose my roommate?
- Is WiFi available in the hostel?
- Are scholarships available?
- Which companies visit for placements?
- Is there a robotics club?
- Can international students apply?

---

## 🧠 How It Works

1. Loads the FAQ dataset.
2. Converts every question into semantic embeddings using the MiniLM model.
3. Converts the user's question into an embedding.
4. Computes cosine similarity.
5. Returns the most relevant answer.

---

## 📊 Dataset

The chatbot currently contains over **180 frequently asked questions** covering all major aspects of college admissions and campus life.

---

## 🔮 Future Improvements

- Voice input
- Multi-language support
- Speech output
- PDF document question answering
- Live admission updates
- Integration with university databases
- User authentication

---

## 👨‍💻 Developed By

**Dipesh  Ramji Dhebe**

B.Tech CSE (AI & ML)

Marwadi University, Rajkot

CodeAlpha AI Internship Project

---

## 📜 License

This project is developed for educational and internship purposes.