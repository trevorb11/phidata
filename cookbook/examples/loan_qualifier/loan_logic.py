"""
Loan Qualification Logic for Different Business Loan Types
"""

from dataclasses import dataclass
from typing import Dict, List, Optional
from enum import Enum


class LoanType(Enum):
    """Supported loan types"""
    SBA = "SBA Loan"
    MCA = "Merchant Cash Advance"
    LINE_OF_CREDIT = "Line of Credit"
    EQUIPMENT_FINANCING = "Equipment Financing"


@dataclass
class BusinessProfile:
    """Business information for loan qualification"""
    annual_revenue: float
    time_in_business_months: int
    credit_score: int
    monthly_revenue: float
    existing_debt: float
    industry: str
    collateral_value: float = 0.0
    equipment_cost: float = 0.0
    average_monthly_sales: float = 0.0


@dataclass
class LoanQualification:
    """Qualification result for a loan type"""
    loan_type: LoanType
    qualified: bool
    estimated_amount: Optional[float]
    estimated_rate: Optional[str]
    reasons: List[str]
    requirements_met: Dict[str, bool]
    recommendations: List[str]


class LoanQualifier:
    """Evaluates business loan qualification across different loan types"""

    def __init__(self):
        pass

    def evaluate_sba_loan(self, profile: BusinessProfile) -> LoanQualification:
        """
        SBA Loan Qualification Criteria:
        - Credit score: 680+
        - Time in business: 24+ months
        - Annual revenue: $50,000+
        - Industry: Not restricted (some exceptions)
        """
        requirements = {
            "Credit Score (680+)": profile.credit_score >= 680,
            "Time in Business (24+ months)": profile.time_in_business_months >= 24,
            "Annual Revenue ($50,000+)": profile.annual_revenue >= 50000,
            "Debt Service Coverage": profile.annual_revenue > (profile.existing_debt * 1.25),
        }

        qualified = all(requirements.values())
        reasons = []
        recommendations = []

        # Calculate estimated amount
        estimated_amount = None
        estimated_rate = None

        if qualified:
            # SBA loans typically range from $50k to $5M
            estimated_amount = min(profile.annual_revenue * 2, 5000000)
            estimated_amount = max(estimated_amount, 50000)
            estimated_rate = "6.5% - 10.5%"
            reasons.append("✓ Meets all SBA loan requirements")
            reasons.append(f"✓ Strong credit profile (Score: {profile.credit_score})")
            reasons.append(f"✓ Established business ({profile.time_in_business_months} months)")
            recommendations.append("Consider SBA 7(a) loan for general business purposes")
            recommendations.append("SBA 504 loan available for real estate or equipment")
            recommendations.append("Prepare detailed business plan and financial statements")
        else:
            for req, met in requirements.items():
                if not met:
                    reasons.append(f"✗ {req} not met")

            if profile.credit_score < 680:
                recommendations.append("Work on improving credit score to 680+")
            if profile.time_in_business_months < 24:
                recommendations.append(f"Build business history (need {24 - profile.time_in_business_months} more months)")
            if profile.annual_revenue < 50000:
                recommendations.append("Increase annual revenue to $50,000+")

        return LoanQualification(
            loan_type=LoanType.SBA,
            qualified=qualified,
            estimated_amount=estimated_amount,
            estimated_rate=estimated_rate,
            reasons=reasons,
            requirements_met=requirements,
            recommendations=recommendations
        )

    def evaluate_mca(self, profile: BusinessProfile) -> LoanQualification:
        """
        Merchant Cash Advance Qualification Criteria:
        - Monthly revenue: $10,000+
        - Time in business: 6+ months
        - Credit score: 500+ (more flexible)
        - Consistent credit card sales
        """
        requirements = {
            "Monthly Revenue ($10,000+)": profile.monthly_revenue >= 10000,
            "Time in Business (6+ months)": profile.time_in_business_months >= 6,
            "Credit Score (500+)": profile.credit_score >= 500,
            "Average Monthly Sales ($8,000+)": profile.average_monthly_sales >= 8000,
        }

        qualified = all(requirements.values())
        reasons = []
        recommendations = []

        estimated_amount = None
        estimated_rate = None

        if qualified:
            # MCA typically 1-2x monthly revenue
            estimated_amount = min(profile.monthly_revenue * 1.5, 500000)
            estimated_rate = "1.15 - 1.40 factor rate (15% - 40%)"
            reasons.append("✓ Meets all MCA requirements")
            reasons.append(f"✓ Sufficient monthly revenue (${profile.monthly_revenue:,.0f})")
            reasons.append("✓ Fast funding available (1-3 business days)")
            recommendations.append("MCA is expensive - consider only for short-term needs")
            recommendations.append("Ensure daily/weekly payments fit your cash flow")
            recommendations.append("Consider if you need fast funding despite higher costs")
        else:
            for req, met in requirements.items():
                if not met:
                    reasons.append(f"✗ {req} not met")

            if profile.monthly_revenue < 10000:
                recommendations.append("Increase monthly revenue to $10,000+")
            if profile.average_monthly_sales < 8000:
                recommendations.append("Build consistent credit card sales volume")

        return LoanQualification(
            loan_type=LoanType.MCA,
            qualified=qualified,
            estimated_amount=estimated_amount,
            estimated_rate=estimated_rate,
            reasons=reasons,
            requirements_met=requirements,
            recommendations=recommendations
        )

    def evaluate_line_of_credit(self, profile: BusinessProfile) -> LoanQualification:
        """
        Business Line of Credit Qualification Criteria:
        - Credit score: 660+
        - Time in business: 12+ months
        - Annual revenue: $25,000+
        - No recent bankruptcies
        """
        requirements = {
            "Credit Score (660+)": profile.credit_score >= 660,
            "Time in Business (12+ months)": profile.time_in_business_months >= 12,
            "Annual Revenue ($25,000+)": profile.annual_revenue >= 25000,
            "Debt-to-Income Ratio": (profile.existing_debt / profile.annual_revenue) < 0.5 if profile.annual_revenue > 0 else False,
        }

        qualified = all(requirements.values())
        reasons = []
        recommendations = []

        estimated_amount = None
        estimated_rate = None

        if qualified:
            # Credit lines typically $10k to $250k
            estimated_amount = min(profile.annual_revenue * 0.5, 250000)
            estimated_amount = max(estimated_amount, 10000)
            estimated_rate = "9% - 25% APR"
            reasons.append("✓ Meets all line of credit requirements")
            reasons.append(f"✓ Good credit profile (Score: {profile.credit_score})")
            reasons.append("✓ Only pay interest on what you use")
            recommendations.append("Revolving credit - great for managing cash flow gaps")
            recommendations.append("Consider secured LOC for lower rates if you have collateral")
            recommendations.append("Maintain good payment history to increase limit over time")
        else:
            for req, met in requirements.items():
                if not met:
                    reasons.append(f"✗ {req} not met")

            if profile.credit_score < 660:
                recommendations.append("Improve credit score to 660+")
            if profile.time_in_business_months < 12:
                recommendations.append(f"Build business history (need {12 - profile.time_in_business_months} more months)")
            if (profile.existing_debt / profile.annual_revenue) >= 0.5:
                recommendations.append("Reduce existing debt to improve debt-to-income ratio")

        return LoanQualification(
            loan_type=LoanType.LINE_OF_CREDIT,
            qualified=qualified,
            estimated_amount=estimated_amount,
            estimated_rate=estimated_rate,
            reasons=reasons,
            requirements_met=requirements,
            recommendations=recommendations
        )

    def evaluate_equipment_financing(self, profile: BusinessProfile) -> LoanQualification:
        """
        Equipment Financing Qualification Criteria:
        - Credit score: 600+
        - Time in business: 6+ months
        - Equipment cost: Identified
        - Industry: Must use equipment
        """
        requirements = {
            "Credit Score (600+)": profile.credit_score >= 600,
            "Time in Business (6+ months)": profile.time_in_business_months >= 6,
            "Equipment Cost Identified": profile.equipment_cost > 0,
            "Sufficient Revenue": profile.annual_revenue >= 20000,
        }

        qualified = all(requirements.values())
        reasons = []
        recommendations = []

        estimated_amount = None
        estimated_rate = None

        if qualified:
            # Equipment financing typically up to 100% of equipment cost
            estimated_amount = profile.equipment_cost
            estimated_rate = "8% - 30% APR"
            reasons.append("✓ Meets all equipment financing requirements")
            reasons.append(f"✓ Equipment value: ${profile.equipment_cost:,.0f}")
            reasons.append("✓ Equipment serves as collateral")
            recommendations.append("Equipment financing typically covers 100% of cost")
            recommendations.append("Terms usually match equipment's useful life (2-7 years)")
            recommendations.append("Consider equipment leasing as an alternative")
        else:
            for req, met in requirements.items():
                if not met:
                    reasons.append(f"✗ {req} not met")

            if profile.equipment_cost == 0:
                recommendations.append("Identify specific equipment and get quotes")
            if profile.credit_score < 600:
                recommendations.append("Improve credit score to 600+")
            if profile.annual_revenue < 20000:
                recommendations.append("Demonstrate sufficient revenue to cover payments")

        return LoanQualification(
            loan_type=LoanType.EQUIPMENT_FINANCING,
            qualified=qualified,
            estimated_amount=estimated_amount,
            estimated_rate=estimated_rate,
            reasons=reasons,
            requirements_met=requirements,
            recommendations=recommendations
        )

    def evaluate_all(self, profile: BusinessProfile) -> List[LoanQualification]:
        """Evaluate qualification for all loan types"""
        return [
            self.evaluate_sba_loan(profile),
            self.evaluate_mca(profile),
            self.evaluate_line_of_credit(profile),
            self.evaluate_equipment_financing(profile),
        ]
