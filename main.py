from asset_manager import AssetManager
from risk_analyzer import RiskAnalyzer
from report_generator import ReportGenerator
from assessment_manager import AssessmentManager


class RiskAssessmentApp:

    def __init__(self):
        self.asset_manager = AssetManager()
        self.risk_analyzer = RiskAnalyzer()
        self.report_generator = ReportGenerator()
        self.assessment_manager = AssessmentManager()
        self.is_running = True

    def display_menu(self):

        print("\n========================================")
        print("Cybersecurity Risk Assessment System")
        print("========================================")

        print("1. Add System Asset")
        print("2. Identify Security Risks")
        print("3. Calculate Risk Score")
        print("4. Create Risk Assessment")
        print("5. View Assessments")
        print("6. Generate Risk Report")
        print("7. Save Report to File")
        print("8. Exit")

    def get_user_choice(self):

        while True:

            try:
                choice = int(input("\nEnter choice: "))

                if 1 <= choice <= 8:
                    return choice

                print("Please enter a number between 1 and 8.")

            except ValueError:
                print("Invalid input.")

    def add_asset_flow(self):

        print("\n--- Add System Asset ---")

        asset_name = input("Asset Name: ")

        asset_types = [
            "Website",
            "Server",
            "Database",
            "Network Device",
            "Application"
        ]

        print("\nSelect Asset Type:")

        for i, asset_type in enumerate(asset_types, start=1):
            print(f"{i}. {asset_type}")

        while True:

            try:
                choice = int(input("Choice: "))

                if 1 <= choice <= len(asset_types):
                    asset_type = asset_types[choice - 1]
                    break

                print("Invalid selection.")

            except ValueError:
                print("Invalid input.")

        self.asset_manager.add_asset(asset_name, asset_type)

        print(f"\nAsset '{asset_name}' added successfully.")

    def identify_risks_flow(self):

        assets = self.asset_manager.get_assets()

        if not assets:
            print("\nNo assets found.")
            return

        print("\nAvailable Assets:")

        for i, asset in enumerate(assets, start=1):
            print(f"{i}. {asset['name']} ({asset['type']})")

        try:
            asset_choice = int(input("\nSelect Asset: "))

            selected_asset = assets[asset_choice - 1]

        except:
            print("Invalid selection.")
            return

        risks = [
            "Weak passwords",
            "Outdated software",
            "Malware risk",
            "Unauthorized access",
            "Data leakage"
        ]

        print("\nAvailable Risks:")

        for i, risk in enumerate(risks, start=1):
            print(f"{i}. {risk}")

        print("6. Done")

        selected_risks = []

        while True:

            try:
                choice = int(input("Select Risk: "))

                if choice == 6:
                    break

                if 1 <= choice <= 5:

                    risk = risks[choice - 1]

                    if risk not in selected_risks:
                        selected_risks.append(risk)

            except ValueError:
                print("Invalid input.")

        self.risk_analyzer.assign_risks(
            selected_asset["name"],
            selected_risks
        )

        print("\nRisks assigned successfully.")

    def calculate_risk_score_flow(self):

        self.risk_analyzer.calculate_all_scores()

        scores = self.risk_analyzer.get_all_scores()

        if not scores:
            print("\nNo risk data available.")
            return

        print("\n========== RISK SCORES ==========")

        for asset_name, info in scores.items():

            print(f"\nAsset: {asset_name}")
            print(f"Risk Score: {info['total_score']}")
            print(f"Risk Level: {info['risk_level']}")
            print(f"Risk Count: {info['risk_count']}")

    def create_assessment_flow(self):

        print("\n--- Create Risk Assessment ---")

        asset = input("Asset Name: ")
        threat = input("Threat: ")
        vulnerability = input("Vulnerability: ")

        while True:

            try:
                likelihood = int(
                    input("Likelihood (1-5): ")
                )

                if 1 <= likelihood <= 5:
                    break

                print("Enter value between 1 and 5")

            except ValueError:
                print("Invalid input")

        while True:

            try:
                impact = int(
                    input("Impact (1-5): ")
                )

                if 1 <= impact <= 5:
                    break

                print("Enter value between 1 and 5")

            except ValueError:
                print("Invalid input")

        assessment = self.assessment_manager.save_assessment(
            asset,
            threat,
            vulnerability,
            likelihood,
            impact
        )

        print("\nAssessment Created Successfully")
        print(f"Risk Score: {assessment['risk_score']}")
        print(f"Risk Level: {assessment['risk_level']}")

    def view_assessments_flow(self):

        assessments = self.assessment_manager.get_assessments()

        if not assessments:
            print("\nNo assessments found.")
            return

        print("\n========== ASSESSMENTS ==========")

        for item in assessments:

            print("\n----------------------------")
            print(f"Asset: {item['asset']}")
            print(f"Threat: {item['threat']}")
            print(f"Vulnerability: {item['vulnerability']}")
            print(f"Likelihood: {item['likelihood']}")
            print(f"Impact: {item['impact']}")
            print(f"Risk Score: {item['risk_score']}")
            print(f"Risk Level: {item['risk_level']}")

    def generate_report_flow(self):

        assets = self.asset_manager.get_assets()

        self.risk_analyzer.calculate_all_scores()

        report = self.report_generator.generate_report(
            assets,
            self.risk_analyzer.get_all_scores()
        )

        print("\n")
        print(report)

    def save_report_flow(self):

        assets = self.asset_manager.get_assets()

        self.risk_analyzer.calculate_all_scores()

        report = self.report_generator.generate_report(
            assets,
            self.risk_analyzer.get_all_scores()
        )

        success = self.report_generator.save_report_to_file()

        if success:
            print("\nReport saved successfully.")

    def run(self):

        print("\nWelcome to the Cybersecurity Risk Assessment System")

        while self.is_running:

            self.display_menu()

            choice = self.get_user_choice()

            if choice == 1:
                self.add_asset_flow()

            elif choice == 2:
                self.identify_risks_flow()

            elif choice == 3:
                self.calculate_risk_score_flow()

            elif choice == 4:
                self.create_assessment_flow()

            elif choice == 5:
                self.view_assessments_flow()

            elif choice == 6:
                self.generate_report_flow()

            elif choice == 7:
                self.save_report_flow()

            elif choice == 8:
                print("\nThank you for using the system.")
                self.is_running = False


if __name__ == "__main__":
    app = RiskAssessmentApp()
    app.run()