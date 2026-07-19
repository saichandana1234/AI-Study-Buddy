class QuizGenerator:
    def generate_quiz(self, topic):

        topic = topic.lower()

        if topic == "python":
            return {
                "question": "What is Python?",
                "options": [
                    "Programming Language",
                    "Operating System",
                    "Database",
                    "Web Browser"
                ],
                "answer": "Programming Language"
            }

        elif topic == "java":
            return {
                "question": "What is Java?",
                "options": [
                    "Programming Language",
                    "Database",
                    "Browser",
                    "Game"
                ],
                "answer": "Programming Language"
            }

        elif topic == "maths":
            return {
                "question": "What is Mathematics?",
                "options": [
                    "Study of Numbers",
                    "Programming Language",
                    "Operating System",
                    "Database"
                ],
                "answer": "Study of Numbers"
            }

        elif topic == "machine learning":
            return {
                "question": "Machine Learning is a branch of?",
                "options": [
                    "Artificial Intelligence",
                    "Networking",
                    "Database",
                    "Cyber Security"
                ],
                "answer": "Artificial Intelligence"
            }
        elif topic == "flask":
           return {
               "question": "Flask is a?",
               "options": [
                   "Python Web Framework",
                   "Database",
                   "Programming Language",
                   "Browser"
                ],
                "answer": "Python Web Framework"
           }

        elif topic == "html":
           return {
              "question": "HTML stands for?",
              "options": [
                  "HyperText Markup Language",
                  "High Transfer Machine Language",
                  "Hyper Tool Markup Language",
                  "Home Text Markup Language"
                ],
                "answer": "HyperText Markup Language"
           }

        elif topic == "css":
            return {
               "question": "CSS is used for?",
               "options": [
                   "Styling Web Pages",
                   "Database",
                   "Programming",
                   "Networking"
                ],
               "answer": "Styling Web Pages"
           }
        elif topic == "artificial intelligence":
           return {
              "question": "Artificial Intelligence is the simulation of?",
              "options": [
                  "Human Intelligence",
                  "Database",
                  "Networking",
                  "Operating System"
               ],
               "answer": "Human Intelligence"
           }
        else:
            return {
                "question": f"What is {topic}?",
                "options": [
                    "Try css",
                    "Try html",
                    "Try flask",
                    "Try python"
                ],
                "answer": "Please enter one of the supported topics."
            }