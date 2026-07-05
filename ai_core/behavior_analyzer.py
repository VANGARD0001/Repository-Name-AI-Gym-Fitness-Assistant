from datetime import datetime

class BehaviorAnalyzer:
    def predict_user_status(self, workout_history):
        """Analyzes past workouts to predict user behavior/consistency"""
        if not workout_history:
            return "New User - Needs Onboarding"
            
        # Get latest workout date
        latest_date = workout_history[-1]["timestamp"]
        if isinstance(latest_date, str):
            # Convert string to datetime if needed
            latest_date = datetime.strptime(latest_date, "%Y-%m-%d %H:%M")
            
        days_inactive = (datetime.now() - latest_date).days
        
        if days_inactive == 0:
            return "Highly Active - Great Momentum! 🔥"
        elif days_inactive <= 2:
            return "Consistent - Keep it up. 👍"
        elif days_inactive <= 7:
            return "Lagging - At risk of breaking routine. ⚠️"
        else:
            return "High Dropout Risk - Needs motivation/notification. 🚨"