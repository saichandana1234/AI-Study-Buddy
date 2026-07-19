"""
AI Chatbot Module
Handles conversational AI interactions with students
"""

class ChatBot:
    def __init__(self):
        """Initialize the chatbot"""
        self.conversation_history = []
    
    def get_response(self, user_message):
        """
        Get a response from the chatbot
        
        Args:
            user_message (str): The user's message
            
        Returns:
            str: The chatbot's response
        """
        self.conversation_history.append({'user': user_message})
        
        # TODO: Implement AI model integration
        # For now, return a placeholder response
        response = self._generate_response(user_message)
        self.conversation_history.append({'assistant': response})
        
        return response
    
    def _generate_response(self, message):
        """Generate a response based on the input message"""
        # Placeholder implementation
        return f"I received your message: '{message}'. This is a placeholder response."
    
    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []

    def get_response(self, message):

        message = message.strip().lower()

        responses = {
            "hi": "Hello! 👋 Welcome to AI Study Buddy. How can I help you today?",

            "hello": "Hi! I'm your AI Study Buddy. Ask me anything about your studies.",

            "how are you": "I'm doing great! I'm ready to help you learn.",

            "what is python":
                "Python is a high-level programming language used for web development, AI, data science, and automation.",

            "what is artificial intelligence":
                "Artificial Intelligence (AI) enables computers to perform tasks that normally require human intelligence.",

            "what is machine learning":
                "Machine Learning is a branch of AI that allows systems to learn from data without explicit programming.",

            "what is flask":
                "Flask is a lightweight Python web framework used to build web applications.",

            "bye":
                "Goodbye! Have a great day and happy learning! 😊"
        }

        return responses.get(
            message,
            "Sorry, I don't know the answer yet. Please ask another study-related question."
        )