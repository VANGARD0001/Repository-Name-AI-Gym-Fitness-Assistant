import cv2
import mediapipe as mp
import numpy as np

class PoseEngine:
    def __init__(self):
        self.mp_pose = mp.solutions.pose
        self.pose = self.mp_pose.Pose(min_detection_confidence=0.8, min_tracking_confidence=0.8)
        self.reset_state()

    def reset_state(self):
        self.counters = {"left": 0, "right": 0, "total": 0}
        self.stages = {"left": "down", "right": "down", "main": "up"}
        self.feedback = "Ready"
        self.is_rep_valid = {"left": True, "right": True, "main": True}

    def calculate_angle(self, a, b, c):
        a, b, c = np.array(a), np.array(b), np.array(c)
        radians = np.arctan2(c[1] - b[1], c[0] - b[0]) - np.arctan2(a[1] - b[1], a[0] - b[0])
        angle = abs(radians * 180.0 / np.pi)
        return 360 - angle if angle > 180 else angle

    def process_frame(self, frame, ex_type):
        image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.pose.process(image)
        if not results.pose_landmarks: return self.counters, "Body Not Visible", 0

        landmarks = results.pose_landmarks.landmark
        def get_c(point): return [landmarks[point.value].x, landmarks[point.value].y]

        res_angle = 0
        
        if ex_type == "bicep_curls":
            for side in ["left", "right"]:
                s = get_c(self.mp_pose.PoseLandmark.LEFT_SHOULDER if side=="left" else self.mp_pose.PoseLandmark.RIGHT_SHOULDER)
                e = get_c(self.mp_pose.PoseLandmark.LEFT_ELBOW if side=="left" else self.mp_pose.PoseLandmark.RIGHT_ELBOW)
                w = get_c(self.mp_pose.PoseLandmark.LEFT_WRIST if side=="left" else self.mp_pose.PoseLandmark.RIGHT_WRIST)
                
                ang = self.calculate_angle(s, e, w)
                if side == "left": res_angle = int(ang)

                if abs(s[0] - e[0]) > 0.12: 
                    self.is_rep_valid[side] = False
                    self.feedback = "ELBOW SWINGING! Fix Form"
                
                if ang > 160: 
                    self.stages[side] = "down"
                    self.is_rep_valid[side] = True 
                
                if ang < 35 and self.stages[side] == "down":
                    if self.is_rep_valid[side]:
                        self.stages[side] = "up"
                        self.counters[side] += 1
                        self.feedback = "Perfect Rep!"
                    else:
                        self.feedback = "Form Failed! Reset Arm"

        elif ex_type == "squats":
            h = get_c(self.mp_pose.PoseLandmark.LEFT_HIP)
            k = get_c(self.mp_pose.PoseLandmark.LEFT_KNEE)
            a = get_c(self.mp_pose.PoseLandmark.LEFT_ANKLE)
            ang = self.calculate_angle(h, k, a)
            res_angle = int(ang)

            if ang > 165: self.stages["main"] = "up"
            if ang < 95 and self.stages["main"] == "up":
                self.stages["main"] = "down"
                self.counters["total"] += 1
                self.feedback = "Good Squat!"
            elif ang < 140 and ang > 100: self.feedback = "Go Deeper!"

        elif ex_type == "pushups":
            s = get_c(self.mp_pose.PoseLandmark.LEFT_SHOULDER)
            e = get_c(self.mp_pose.PoseLandmark.LEFT_ELBOW)
            w = get_c(self.mp_pose.PoseLandmark.LEFT_WRIST)
            ang = self.calculate_angle(s, e, w)
            res_angle = int(ang)

            if ang > 160: self.stages["main"] = "up"
            if ang < 70 and self.stages["main"] == "up":
                self.stages["main"] = "down"
                self.counters["total"] += 1
                self.feedback = "Perfect Pushup!"
            elif 70 < ang < 140: self.feedback = "Lower Chest More"

        return self.counters, self.feedback, res_angle