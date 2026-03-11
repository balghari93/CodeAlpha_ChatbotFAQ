import json
import nltk
import numpy as np
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Download required NLTK data
nltk.download('punkt', quiet=True)
nltk.download('stopwords', quiet=True)
nltk.download('punkt_tab', quiet=True)

# ─── Load FAQ Data ────────────────────────────────────────────────
def load_faqs(filepath='faqs.json'):
    with open(filepath, 'r') as f:
        return json.load(f)

# ─── Text Preprocessing ───────────────────────────────────────────
def preprocess(text):
    tokens = word_tokenize(text.lower())
    stop_words = set(stopwords.words('english'))
    cleaned = [t for t in tokens if t.isalpha() and t not in stop_words]
    return ' '.join(cleaned)

# ─── Build FAQ Chatbot Class ──────────────────────────────────────
class FAQChatbot:
    def __init__(self, faq_file='faqs.json'):
        self.faqs = load_faqs(faq_file)
        self.questions = [preprocess(faq['question']) for faq in self.faqs]
        self.answers = [faq['answer'] for faq in self.faqs]
        self.original_questions = [faq['question'] for faq in self.faqs]

        # Build TF-IDF matrix
        self.vectorizer = TfidfVectorizer()
        self.tfidf_matrix = self.vectorizer.fit_transform(self.questions)

    def get_response(self, user_input):
        if not user_input.strip():
            return "Please enter a question."

        processed_input = preprocess(user_input)
        if not processed_input:
            return "I didn't understand that. Could you rephrase?"

        user_vec = self.vectorizer.transform([processed_input])
        scores = cosine_similarity(user_vec, self.tfidf_matrix)[0]
        best_idx = np.argmax(scores)
        best_score = scores[best_idx]

        # Confidence threshold
        if best_score < 0.1:
            return "Sorry, I couldn't find a matching answer. Please try rephrasing your question or contact support."

        return self.answers[best_idx]

    def get_all_questions(self):
        return self.original_questions


# ─── Run in Terminal (No UI) ──────────────────────────────────────
if __name__ == '__main__':
    bot = FAQChatbot()
    print("=" * 50)
    print("   FAQ Chatbot — CodeAlpha Task 2")
    print("   Type 'quit' to exit | 'list' for all FAQs")
    print("=" * 50)

    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() in ['quit', 'exit', 'bye']:
            print("Bot: Goodbye! Have a great day! 👋")
            break
        elif user_input.lower() == 'list':
            print("\nAvailable FAQs:")
            for i, q in enumerate(bot.get_all_questions(), 1):
                print(f"  {i}. {q}")
        else:
            response = bot.get_response(user_input)
            print(f"Bot: {response}")
