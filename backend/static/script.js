// AI Study Buddy - Frontend JavaScript

document.addEventListener('DOMContentLoaded', function() {
    const sendBtn = document.getElementById('send-btn');
    const chatInput = document.getElementById('chat-input');
    const chatBox = document.getElementById('chat-box');

    sendBtn.addEventListener('click', sendMessage);
    chatInput.addEventListener('keypress', function(event) {
        if (event.key === 'Enter') {
            sendMessage();
        }
    });

    function sendMessage() {
        const message = chatInput.value.trim();
        if (!message) return;

        // Display user message
        displayMessage(message, 'user');
        chatInput.value = '';

        // Send to backend
        fetch('http://localhost:5000/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ message: message })
        })
        .then(response => response.json())
        .then(data => {
            displayMessage(data.reply, 'bot');
        })
        .catch(error => {
            console.error('Error:', error);
            displayMessage('Sorry, an error occurred.', 'bot');
        });
    }

    function displayMessage(text, sender) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${sender}`;
        messageDiv.textContent = text;
        chatBox.appendChild(messageDiv);
        chatBox.scrollTop = chatBox.scrollHeight;
    }
});
document.getElementById("quiz-btn").addEventListener("click", function() {
    const topic = document.getElementById("quiz-topic").value;

    fetch("/quiz", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ topic: topic })
    })
    .then(response => response.json())
    .then(data => {
    document.getElementById("quiz-result").innerHTML = `
        <h3>${data.question}</h3>
        <ul>
            <li>A. ${data.options[0]}</li>
            <li>B. ${data.options[1]}</li>
            <li>C. ${data.options[2]}</li>
            <li>D. ${data.options[3]}</li>
        </ul>
        <p><strong>Answer:</strong> ${data.answer}</p>
    `;
});
});
document.getElementById("summarize-btn").addEventListener("click", function() {
    const text = document.getElementById("summary-text").value;

    fetch("/summarize", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ text: text })
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById("summary-result").innerHTML =
            `<p>${data.summary}</p>`;
    })
    .catch(error => console.error(error));
});
document.getElementById("profile-btn").addEventListener("click", function () {

    const name = document.getElementById("student-name").value;
    const course = document.getElementById("student-course").value;
    const department = document.getElementById("student-department").value;

    document.getElementById("profile-result").innerHTML = `
        <h3>Student Details</h3>
        <p><strong>Name:</strong> ${name}</p>
        <p><strong>Course:</strong> ${course}</p>
        <p><strong>Department:</strong> ${department}</p>
    `;
});