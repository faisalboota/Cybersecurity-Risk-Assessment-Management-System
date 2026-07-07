import json
import os


class AssessmentManager:

    def __init__(self):
        self.file_path = "data/assessments.json"

        if not os.path.exists("data"):
            os.makedirs("data")

        if not os.path.exists(self.file_path):
            with open(self.file_path, "w") as file:
                json.dump([], file)

    def save_assessment(
        self,
        asset,
        threat,
        vulnerability,
        likelihood,
        impact
    ):

        risk_score = likelihood * impact

        if risk_score <= 5:
            risk_level = "Low"

        elif risk_score <= 12:
            risk_level = "Medium"

        elif risk_score <= 19:
            risk_level = "High"

        else:
            risk_level = "Critical"

        assessment = {
            "asset": asset,
            "threat": threat,
            "vulnerability": vulnerability,
            "likelihood": likelihood,
            "impact": impact,
            "risk_score": risk_score,
            "risk_level": risk_level
        }

        with open(self.file_path, "r") as file:
            data = json.load(file)

        data.append(assessment)

        with open(self.file_path, "w") as file:
            json.dump(data, file, indent=4)

        return assessment

    def get_assessments(self):

        with open(self.file_path, "r") as file:
            return json.load(file)