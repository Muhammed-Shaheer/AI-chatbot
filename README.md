# AI Chatbot Web Application

A full stack AI-powered chatbot built using **Flask** (backend), **Gemini API** (AI engine), and **HTML/CSS/JavaScript** (frontend).

## Features
- Clean, responsive chat interface
- Real-time AI responses powered by Google's Gemini API
- REST API endpoint (`/chat`) connecting frontend and backend
- Typing indicator for better user experience

## Tech Stack
| Layer      | Technology              |
|------------|--------------------------|
| Frontend   | HTML, CSS, JavaScript    |
| Backend    | Python (Flask)           |
| AI Engine  | Google Gemini API        |

## How It Works
1. User types a message in the chat box
2. JavaScript sends the message to the Flask backend via a `fetch()` POST request to `/chat`
3. Flask forwards the message to the Gemini API
4. The AI-generated response is sent back as JSON and displayed in the chat window

## Setup Instructions

1. **Clone the repository**
   ```
   git clone <your-repo-url>
   cd ai-chatbot
   ```

2. **Install dependencies**
   ```
   pip install -r requirements.txt
   ```

3. **Get a free Gemini API key**
   - Visit https://aistudio.google.com/app/apikey
   - Generate a key

4. **Set the API key as an environment variable**

   Windows (Command Prompt):
   ```
   set GEMINI_API_KEY=your_key_here
   ```

   Windows (PowerShell):
   ```
   $env:GEMINI_API_KEY="your_key_here"
   ```

5. **Run the app**
   ```
   python app.py
   ```

6. Open your browser and go to `http://127.0.0.1:5000`

## Project Structure
```
ai-chatbot/
│── app.py                # Flask backend
│── requirements.txt      # Python dependencies
│── templates/
│   └── index.html        # Chat interface
│── static/
│   ├── style.css         # Styling
│   └── script.js         # Frontend logic
```

## Author
Muhammed Shaheer
