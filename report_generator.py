import json
from datetime import datetime


class ReportGenerator:

    def __init__(self):
        self.file_path = "data/assessments.json"

    def generate_report(self):

        try:
            with open(self.file_path, "r") as file:
                assessments = json.load(file)

        except:
            return "No assessment data found."

        if not assessments:
            return "No assessments available."

        report = []
        report.append("=" * 70)
        report.append("CYBERSECURITY RISK ASSESSMENT REPORT")
        report.append("=" * 70)
        report.append(
            f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        )
        report.append("")

        total = len(assessments)

        low = 0
        medium = 0
        high = 0
        critical = 0

        for item in assessments:

            level = item["risk_level"]

            if level == "Low":
                low += 1

            elif level == "Medium":
                medium += 1

            elif level == "High":
                high += 1

            elif level == "Critical":
                critical += 1

        report.append("EXECUTIVE SUMMARY")
        report.append("-" * 70)
        report.append(f"Total Assessments: {total}")
        report.append(f"Critical Risks: {critical}")
        report.append(f"High Risks: {high}")
        report.append(f"Medium Risks: {medium}")
        report.append(f"Low Risks: {low}")
        report.append("")

        report.append("=" * 70)
        report.append("RISK DETAILS")
        report.append("=" * 70)

        for item in assessments:

            report.append(f"\nAsset: {item['asset']}")
            report.append(f"Threat: {item['threat']}")
            report.append(
                f"Vulnerability: {item['vulnerability']}"
            )
            report.append(
                f"Likelihood: {item['likelihood']}"
            )
            report.append(
                f"Impact: {item['impact']}"
            )
            report.append(
                f"Risk Score: {item['risk_score']}"
            )
            report.append(
                f"Risk Level: {item['risk_level']}"
            )

        report.append("\n" + "=" * 70)
        report.append("RECOMMENDATIONS")
        report.append("=" * 70)

        report.append(
            "1. Address Critical risks immediately."
        )
        report.append(
            "2. Apply security updates regularly."
        )
        report.append(
            "3. Use Multi-Factor Authentication."
        )
        report.append(
            "4. Conduct security awareness training."
        )
        report.append(
            "5. Review risks periodically."
        )

        report.append("\n" + "=" * 70)

        return "\n".join(report)

    def save_report(self):

        report = self.generate_report()

        with open(
            "reports/cyber_risk_report.txt",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(report)

        return True