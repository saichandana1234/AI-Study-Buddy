"""
Test Suite for AI Study Buddy
"""

import unittest
import sys
import os

# Add backend directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))

from app import app
from chatbot import ChatBot
from quiz_generator import QuizGenerator
from summarizer import Summarizer

class TestChatBot(unittest.TestCase):
    def setUp(self):
        self.chatbot = ChatBot()
    
    def test_get_response(self):
        """Test chatbot response generation"""
        response = self.chatbot.get_response("What is Python?")
        self.assertIsNotNone(response)
        self.assertIsInstance(response, str)
    
    def test_clear_history(self):
        """Test clearing conversation history"""
        self.chatbot.get_response("Test message")
        self.chatbot.clear_history()
        self.assertEqual(len(self.chatbot.conversation_history), 0)

class TestQuizGenerator(unittest.TestCase):
    def setUp(self):
        self.quiz_generator = QuizGenerator()
    
    def test_generate_quiz(self):
        """Test quiz generation"""
        quiz = self.quiz_generator.generate("Python Basics", 5)
        self.assertEqual(quiz['topic'], "Python Basics")
        self.assertEqual(len(quiz['questions']), 5)

class TestSummarizer(unittest.TestCase):
    def setUp(self):
        self.summarizer = Summarizer()
    
    def test_summarize(self):
        """Test text summarization"""
        text = "Python is a high-level programming language. It is easy to learn."
        summary = self.summarizer.summarize(text)
        self.assertIsNotNone(summary)
        self.assertIsInstance(summary, str)

class TestApp(unittest.TestCase):
    def setUp(self):
        self.app = app
        self.client = self.app.test_client()
    
    def test_health_check(self):
        """Test health check endpoint"""
        response = self.client.get('/health')
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()
