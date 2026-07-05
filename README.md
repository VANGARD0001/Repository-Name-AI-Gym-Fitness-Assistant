# AI-Powered Fitness Ecosystem 🏋️‍♂️🤖

An advanced, modular AI system designed as a smart personal trainer and dietician. This project uses real-time computer vision to track workout forms and provides local data-driven health insights.

## 🚀 Deliverables Fulfilled
1. **Fully Functional AI-based Gym System:** Integrated real-time tracking for Bicep Curls, Squats, and Pushups.
2. **Modular AI Models:** 
   - `pose_engine.py`: Workout detection and form validation.
   - `diet_engine.py`: BMI-based diet recommendations.
   - `behavior_analyzer.py`: User consistency and dropout risk prediction.
3. **Backend APIs & Integration:** FastAPI integration with Local MongoDB for high-speed data persistence.
4. **Documentation:** Comprehensive testing reports and system architecture.
5. **Admin Dashboard:** Centralized analytics for monitoring user performance and behavior insights.

## 🛠 Tech Stack
- **Languages:** Python, JavaScript
- **Frameworks:** FastAPI, MediaPipe, Chart.js
- **Database:** MongoDB (Local Community Server)
- **APIs:** Web Speech API (for AI Coach Voice Feedback)

## ⚙️ Setup Instructions
1. **Database:** Ensure MongoDB Community Server is running on `localhost:27017`.
2. **Environment:** Activate virtual env using `venv\Scripts\activate`.
3. **Dependencies:** Install using `pip install -r requirements.txt`.
4. **Run Server:** `uvicorn backend.main:app --reload`
5. **Access App:** Open `http://127.0.0.1:8000` in your browser.

## 📁 Project Structure
```text
├── backend/
│   ├── main.py                # API & Logic Integration
│   └── database.py            # Local MongoDB Connection
├── ai_core/
│   ├── pose_engine.py         # AI Workout Detection
│   ├── diet_engine.py         # AI Diet Recommendations
│   └── behavior_analyzer.py   # AI Behavior Prediction
├── frontend/
│   ├── index.html             # User Dashboard
│   ├── admin.html             # Admin Analytics
│   └── gym.png                # System Favicon
└── requirements.txt           # Project Dependencies