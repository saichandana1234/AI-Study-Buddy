# AI Study Buddy

An intelligent study companion application that leverages AI technology to help students learn more effectively.

## Features

- **AI Chatbot**: Interactive chat with an AI tutor for personalized learning assistance
- **Quiz Generator**: Automatically generate quizzes on any topic with multiple-choice questions
- **Text Summarizer**: Quickly summarize study materials and extract key points
- **Student Profile**: Track progress and learning history

## Project Structure

```
AI-Study-Buddy/
├── frontend/           # Web interface
│   ├── index.html
│   ├── styles.css
│   ├── script.js
│   └── assets/
├── backend/            # Flask API server
│   ├── app.py
│   ├── chatbot.py
│   ├── quiz_generator.py
│   ├── summarizer.py
│   └── requirements.txt
├── database/           # SQLite databases
├── models/             # AI models
├── docs/               # Documentation
├── tests/              # Unit tests
└── README.md
```

## Installation

### Prerequisites
- Python 3.8+
- Node.js (optional, for frontend development)

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the Flask application:
   ```bash
   python app.py
   ```

### Frontend Setup

1. Open `frontend/index.html` in your browser or set up a local server

## Usage

1. Start the backend server (runs on `http://localhost:5000`)
2. Open the frontend interface in your browser
3. Interact with the AI tutor, generate quizzes, or summarize texts

## API Endpoints

- `POST /chat` - Send a message to the chatbot
- `POST /quiz` - Generate a quiz
- `POST /summarize` - Summarize text
- `GET /health` - Health check

## Testing

Run the test suite:
```bash
python -m unittest tests/test_app.py
```

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues.

## License

This project is licensed under the MIT License.

## Author

Created as an AI study buddy project.
