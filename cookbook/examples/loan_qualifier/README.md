# Business Loan Qualifier

A Streamlit web application that helps business owners understand which loan types they may qualify for based on their business profile.

## Overview

This tool evaluates business eligibility for four common loan types:

1. **SBA Loans** - Government-backed loans with favorable terms
2. **Merchant Cash Advance (MCA)** - Fast funding based on future sales
3. **Line of Credit** - Revolving credit for managing cash flow
4. **Equipment Financing** - Loans specifically for purchasing equipment

## Features

- **Interactive Form**: Easy-to-use interface for entering business information
- **Real-time Qualification**: Instant evaluation against standard lending criteria
- **Detailed Analysis**: See exactly which requirements you meet or miss
- **Estimated Amounts**: Get approximate loan amounts and rates
- **Actionable Recommendations**: Receive guidance on improving qualification chances
- **Multiple Views**: Compare all loan types or view only qualified options

## Installation

1. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the Streamlit app:
```bash
streamlit run app.py
```

The app will open in your default web browser (typically at `http://localhost:8501`).

## How to Use

1. **Enter Business Information** in the sidebar:
   - Annual and monthly revenue
   - Time in business
   - Credit score
   - Existing debt
   - Industry
   - Additional details (card sales, collateral, equipment costs)

2. **Click "Check Loan Qualification"** to evaluate your business

3. **Review Results**:
   - See which loan types you qualify for
   - Check estimated loan amounts and rates
   - Review requirements checklist
   - Read personalized recommendations

4. **Explore Options**:
   - Use the tabs to view all loan types or only qualified ones
   - Expand sections to see detailed requirements and recommendations

## Loan Qualification Criteria

### SBA Loan
- Credit Score: 680+
- Time in Business: 24+ months
- Annual Revenue: $50,000+
- Adequate debt service coverage

### Merchant Cash Advance (MCA)
- Monthly Revenue: $10,000+
- Time in Business: 6+ months
- Credit Score: 500+
- Average Monthly Card Sales: $8,000+

### Line of Credit
- Credit Score: 660+
- Time in Business: 12+ months
- Annual Revenue: $25,000+
- Debt-to-Income Ratio: < 50%

### Equipment Financing
- Credit Score: 600+
- Time in Business: 6+ months
- Identified equipment with cost
- Sufficient revenue: $20,000+

## Important Notes

- **Educational Tool**: This application provides estimated qualification based on general lending criteria
- **Not Financial Advice**: Results are approximations and not guarantees
- **Lender Variation**: Actual qualification, amounts, and rates vary by lender
- **Consult Professionals**: Always speak with lenders directly and consider consulting a financial advisor

## File Structure

```
loan_qualifier/
├── app.py              # Streamlit web interface
├── loan_logic.py       # Qualification logic and criteria
├── requirements.in     # Direct dependencies
├── requirements.txt    # Pinned dependencies
└── README.md          # This file
```

## Customization

You can customize the qualification criteria by modifying the evaluation methods in `loan_logic.py`:

- `evaluate_sba_loan()` - SBA loan criteria
- `evaluate_mca()` - MCA criteria
- `evaluate_line_of_credit()` - Line of credit criteria
- `evaluate_equipment_financing()` - Equipment financing criteria

## Example Scenarios

### Scenario 1: Established Retail Business
- Annual Revenue: $250,000
- Time in Business: 36 months
- Credit Score: 720
- **Likely qualifies for**: SBA Loan, Line of Credit, MCA

### Scenario 2: New Restaurant
- Annual Revenue: $180,000
- Time in Business: 18 months
- Credit Score: 650
- **Likely qualifies for**: Line of Credit, MCA

### Scenario 3: Service Business with Equipment Needs
- Annual Revenue: $120,000
- Time in Business: 24 months
- Credit Score: 680
- Equipment Cost: $50,000
- **Likely qualifies for**: SBA Loan, Equipment Financing, Line of Credit

## Support

For issues or questions, please consult with financial professionals or contact lenders directly for accurate loan information.

## Disclaimer

This tool is for informational purposes only. Loan qualification depends on many factors including but not limited to those evaluated here. Always consult with qualified financial professionals before making business financing decisions.
