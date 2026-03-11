from flask import Flask, request, jsonify, render_template
from chatbot import FAQChatbot

app = Flask(__name__)
bot = FAQChatbot()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    data = request.get_json()
    user_question = data.get('question', '')
    answer = bot.get_response(user_question)
    return jsonify({'answer': answer})

@app.route('/faqs', methods=['GET'])
def get_faqs():
    return jsonify({'faqs': bot.get_all_questions()})

if __name__ == '__main__':
    print("🤖 FAQ Chatbot is running at http://127.0.0.1:5000")
    app.run(debug=True)
