"""
Risk Analyzer module for identifying and scoring security risks.
Handles risk assignment and calculation for each asset.
"""

class RiskAnalyzer:
    def __init__(self):
        """Initialize the risk analyzer with risk score mappings."""
        # Risk severity mapping
        self.risk_severity = {
            'Weak passwords': 2,
            'Outdated software': 3,
            'Malware risk': 3,
            'Unauthorized access': 3,
            'Data leakage': 2
        }
        
        # Risk recommendations
        self.risk_recommendations = {
            'Weak passwords': 'Implement strong password policies and multi-factor authentication',
            'Outdated software': 'Regularly update and patch all software',
            'Malware risk': 'Install and maintain antivirus/anti-malware software',
            'Unauthorized access': 'Implement access controls and regular security audits',
            'Data leakage': 'Encrypt sensitive data and implement data loss prevention measures'
        }
        
        # Store risk data for assets
        self.asset_risks = {}
        self.risk_scores = {}

    def assign_risks(self, asset_name, risks):
        """
        Assign risks to an asset.
        
        Args:
            asset_name (str): Name of the asset
            risks (list): List of risk strings
        """
        self.asset_risks[asset_name] = risks
        # Reset scores to trigger recalculation
        if asset_name in self.risk_scores:
            del self.risk_scores[asset_name]

    def get_risks_for_asset(self, asset_name):
        """
        Get all risks assigned to an asset.
        
        Args:
            asset_name (str): Name of the asset
            
        Returns:
            list: List of risks or empty list if none
        """
        return self.asset_risks.get(asset_name, [])

    def calculate_risk_score(self, asset_name):
        """
        Calculate the risk score for a specific asset.
        
        Args:
            asset_name (str): Name of the asset
            
        Returns:
            dict: Contains total_score, risk_level, and risk_count
        """
        risks = self.asset_risks.get(asset_name, [])
        
        if not risks:
            return None
        
        # Calculate total score
        total_score = 0
        risk_details = []
        
        for risk in risks:
            score = self.risk_severity.get(risk, 1)  # Default to Low Risk if not found
            total_score += score
            risk_details.append({
                'risk': risk,
                'score': score,
                'recommendation': self.risk_recommendations.get(risk, 'Implement security best practices')
            })
        
        # Determine risk level
        if total_score <= 3:
            risk_level = 'Low'
        elif total_score <= 6:
            risk_level = 'Medium'
        else:
            risk_level = 'High'
        
        # Store the score information
        score_info = {
            'total_score': total_score,
            'risk_level': risk_level,
            'risk_count': len(risks),
            'risk_details': risk_details
        }
        
        self.risk_scores[asset_name] = score_info
        return score_info

    def calculate_all_scores(self):
        """
        Calculate risk scores for all assets.
        
        Returns:
            dict: Dictionary of all asset scores
        """
        for asset_name in self.asset_risks.keys():
            self.calculate_risk_score(asset_name)
        return self.risk_scores

    def get_all_scores(self):
        """
        Get all calculated risk scores.
        
        Returns:
            dict: Dictionary of all asset scores
        """
        return self.risk_scores

    def get_recommendation(self, risk):
        """
        Get recommendation for a specific risk.
        
        Args:
            risk (str): Name of the risk
            
        Returns:
            str: Recommendation text
        """
        return self.risk_recommendations.get(risk, 'Implement general security improvements')

    def get_risk_level_description(self, level):
        """
        Get a description of the risk level.
        
        Args:
            level (str): Risk level (Low, Medium, High)
            
        Returns:
            str: Description of the risk level
        """
        descriptions = {
            'Low': 'Minimal risk, routine monitoring recommended',
            'Medium': 'Moderate risk, should be addressed in the near term',
            'High': 'Critical risk, immediate action required'
        }
        return descriptions.get(level, 'Risk level not specified')