class DietEngine:
    def calculate_bmi(self, weight, height_cm):
        height_m = height_cm / 100
        return round(weight / (height_m ** 2), 2)

    def generate_plan(self, goal, timeline, bmi):
        plan = f"Timeline: {timeline} Months. "
        
        # BMI based warning
        if bmi > 25:
            plan += "BMI indicates overweight. Calorie deficit is strictly recommended. "
        elif bmi < 18.5:
            plan += "BMI indicates underweight. Caloric surplus with protein focus needed. "
            
        # Goal based AI diet
        if goal == "Muscle Gain":
            plan += "Diet: High protein (Chicken, Soya, Eggs). Workout: Heavy compound lifts."
        elif goal == "Fat Loss":
            plan += "Diet: Low carb, high fiber salads. Workout: High-intensity interval training (HIIT)."
        else:
            plan += "Diet: Balanced macros. Workout: 30 mins daily mobility and cardio."
            
        return plan