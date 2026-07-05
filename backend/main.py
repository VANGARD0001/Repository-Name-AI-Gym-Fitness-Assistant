from fastapi import FastAPI, WebSocket, HTTPException
from fastapi.responses import HTMLResponse, FileResponse
from pydantic import BaseModel
import cv2
import numpy as np
import base64
import json
import os
from datetime import datetime

# Import Database
from backend.database import profiles_col, workouts_col

# Import AI Engines
from ai_core.pose_engine import PoseEngine
from ai_core.diet_engine import DietEngine
from ai_core.behavior_analyzer import BehaviorAnalyzer

app = FastAPI(title="AI Fitness Universe (Local)")

pose_engine = PoseEngine()
diet_engine = DietEngine()
behavior_analyzer = BehaviorAnalyzer()

# --- Models ---
class UserProfile(BaseModel):
    name: str
    weight: float
    height: float
    goal: str
    timeline: int
    habits: str

class WorkoutSession(BaseModel):
    user_name: str
    exercise: str
    left_reps: int
    right_reps: int
    avg_score: float

# --- Routes ---
@app.get("/")
async def get_frontend():
    with open("frontend/index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(f.read())

@app.get('/favicon.ico', include_in_schema=False)
async def favicon():
    if os.path.exists(os.path.join('frontend', 'gym.png')):
        return FileResponse(os.path.join('frontend', 'gym.png'))
    return None

@app.post("/save-profile")
async def save_profile(profile: UserProfile):
    try:
        bmi = diet_engine.calculate_bmi(profile.weight, profile.height)
        plan = diet_engine.generate_plan(profile.goal, profile.timeline, bmi)
        
        data = profile.dict()
        data.update({"bmi": bmi, "ai_plan": plan, "created_at": datetime.now()})
        
        # Save to Local MongoDB
        profiles_col.update_one({"name": profile.name}, {"$set": data}, upsert=True)
        print(f"✅ Profile Saved for: {profile.name}")
        return {"status": "Success", "bmi": bmi, "plan": plan}
    except Exception as e:
        print(f"❌ Error Saving Profile: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/get-users")
async def get_users():
    users = profiles_col.find({}, {"name": 1, "_id": 0})
    return [u["name"] for u in users]

@app.get("/get-user-stats/{name}")
async def get_user_stats(name: str):
    cursor = workouts_col.find({"user_name": name}).sort("timestamp", 1)
    history = []
    for doc in cursor:
        doc["_id"] = str(doc["_id"])
        doc["timestamp"] = doc["timestamp"].strftime("%Y-%m-%d %H:%M")
        history.append(doc)
    
    # Behavior Prediction
    status = behavior_analyzer.predict_user_status(history)
    print(f"📊 Behavior Insight [{name}]: {status}")
    return history

@app.post("/save-workout")
async def save_workout(session: WorkoutSession):
    try:
        data = session.dict()
        data["timestamp"] = datetime.now()
        workouts_col.insert_one(data)
        print(f"✅ Workout Saved: {session.exercise} by {session.user_name}")
        return {"status": "Success"}
    except Exception as e:
        print(f"❌ Error Saving Workout: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# --- WebSockets ---
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    pose_engine.reset_state()
    try:
        while True:
            msg = await websocket.receive_text()
            data = json.loads(msg)
            img = cv2.imdecode(np.frombuffer(base64.b64decode(data['image'].split(',')[1]), np.uint8), cv2.IMREAD_COLOR)
            
            if img is not None:
                counts, feed, angle = pose_engine.process_frame(img, data['type'])
                await websocket.send_json({
                    "l_count": counts['left'],
                    "r_count": counts['right'],
                    "t_count": counts['total'],
                    "feed": feed,
                    "angle": angle
                })
    except Exception as e:
        print("Session Ended")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)