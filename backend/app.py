"""
AI Study Buddy - Flask Backend Application
"""

from flask import Flask, request, jsonify,  render_template
from flask_cors import CORS
from chatbot import ChatBot
from quiz_generator import QuizGenerator
from summarizer import Summarizer

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')
CORS(app)

# Initialize components
chatbot = ChatBot()
quiz_generator = QuizGenerator()
summarizer = Summarizer()

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat requests"""
    data = request.json
    user_message = data.get('message', '')
    
    if not user_message:
        return jsonify({'error': 'Empty message'}), 400
    
    response = chatbot.get_response(user_message)
    return jsonify({'reply': response})

@app.route('/quiz', methods=['POST'])
def generate_quiz():
    data = request.json
    topic = data.get('topic', '')

    quiz = quiz_generator.generate_quiz(topic)

    return jsonify(quiz)

@app.route('/summarize', methods=['POST'])
def summarize():
    """Summarize text"""
    data = request.json
    text = data.get('text', '')
    
    if not text:
        return jsonify({'error': 'Empty text'}), 400
    
    summary = summarizer.summarize(text)
    return jsonify({'summary': summary})

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy'}), 200

if __name__ == '__main__':
    app.run(debug=True, host='localhost', port=5000)
