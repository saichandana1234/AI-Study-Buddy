class QuizGenerator:
    def generate_quiz(self, topic):
        return {
            "question": f"What is {topic}?",
            "options": [
                "Programming Language",
                "Animal",
                "Operating System",
                "Hardware"
            ],
            "answer": "Programming Language"
        }