# 🤖 Task 2: FAQ Chatbot — CodeAlpha Internship

## 📁 Project Structure
```
Task2_ChatbotFAQ/
├── app.py              ← Flask web server (run this)
├── chatbot.py          ← NLP chatbot logic
├── faqs.json           ← FAQ data (edit to customize)
├── requirements.txt    ← Python dependencies
└── templates/
    └── index.html      ← Chat UI
```

## ⚙️ Setup & Run

### Step 1 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 2 — Run the app
```bash
python app.py
```

### Step 3 — Open in browser
```
http://127.0.0.1:5000
```

## 🧪 Test Without UI (Terminal Only)
```bash
python chatbot.py
```

## ✏️ Customize FAQs
Edit `faqs.json` to add your own questions and answers:
```json
[
  {
    "question": "Your question here?",
    "answer": "Your answer here."
  }
]
```

## 🧠 How It Works
1. User types a question
2. Text is cleaned using NLTK (tokenize, remove stopwords)
3. TF-IDF vectorizer converts text to numbers
4. Cosine similarity finds the most matching FAQ
5. Best matching answer is returned to the user
