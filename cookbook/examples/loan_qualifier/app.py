"""
Business Loan Qualification Web App

This Streamlit app helps business owners understand which loan types they may qualify for
based on their business profile.
"""

import streamlit as st
from loan_logic import BusinessProfile, LoanQualifier, LoanType


def format_currency(amount: float) -> str:
    """Format currency values"""
    return f"${amount:,.0f}"


def display_qualification_card(qualification):
    """Display a qualification result card"""
    # Determine card color based on qualification status
    if qualification.qualified:
        st.success(f"### ✓ {qualification.loan_type.value}")
    else:
        st.error(f"### ✗ {qualification.loan_type.value}")

    # Create columns for better layout
    col1, col2 = st.columns(2)

    with col1:
        if qualification.qualified and qualification.estimated_amount:
            st.metric("Estimated Loan Amount", format_currency(qualification.estimated_amount))
        else:
            st.metric("Estimated Loan Amount", "Not Qualified")

    with col2:
        if qualification.qualified and qualification.estimated_rate:
            st.metric("Estimated Rate/Cost", qualification.estimated_rate)
        else:
            st.metric("Estimated Rate/Cost", "N/A")

    # Requirements section
    with st.expander("📋 Requirements Checklist", expanded=False):
        for requirement, met in qualification.requirements_met.items():
            if met:
                st.markdown(f"✅ {requirement}")
            else:
                st.markdown(f"❌ {requirement}")

    # Reasons section
    if qualification.reasons:
        st.markdown("**Analysis:**")
        for reason in qualification.reasons:
            st.markdown(f"- {reason}")

    # Recommendations section
    if qualification.recommendations:
        with st.expander("💡 Recommendations", expanded=qualification.qualified):
            for rec in qualification.recommendations:
                st.markdown(f"- {rec}")

    st.divider()


def main():
    st.set_page_config(
        page_title="Business Loan Qualifier",
        page_icon="💰",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # Header
    st.title("💰 Business Loan Qualifier")
    st.markdown("""
    **Find out which loan types your business may qualify for!**

    This tool evaluates your eligibility for:
    - **SBA Loans**: Traditional government-backed loans with favorable terms
    - **Merchant Cash Advance (MCA)**: Fast funding based on future sales
    - **Line of Credit**: Revolving credit for managing cash flow
    - **Equipment Financing**: Loans specifically for purchasing equipment
    """)

    st.divider()

    # Sidebar for business information input
    with st.sidebar:
        st.header("📊 Business Information")
        st.markdown("Enter your business details below:")

        # Basic business info
        annual_revenue = st.number_input(
            "Annual Revenue ($)",
            min_value=0.0,
            value=150000.0,
            step=10000.0,
            help="Total gross revenue for the past 12 months"
        )

        monthly_revenue = st.number_input(
            "Average Monthly Revenue ($)",
            min_value=0.0,
            value=12500.0,
            step=1000.0,
            help="Average monthly gross revenue"
        )

        time_in_business = st.number_input(
            "Time in Business (months)",
            min_value=0,
            value=36,
            step=1,
            help="How many months has your business been operating?"
        )

        credit_score = st.slider(
            "Personal Credit Score",
            min_value=300,
            max_value=850,
            value=700,
            step=10,
            help="Your personal credit score (FICO)"
        )

        existing_debt = st.number_input(
            "Existing Business Debt ($)",
            min_value=0.0,
            value=25000.0,
            step=5000.0,
            help="Total outstanding business debt"
        )

        industry = st.selectbox(
            "Industry",
            options=[
                "Retail",
                "Restaurant/Food Service",
                "Professional Services",
                "Healthcare",
                "Construction",
                "Manufacturing",
                "Technology",
                "Other"
            ],
            help="Primary industry of your business"
        )

        st.divider()
        st.subheader("Additional Information")

        average_monthly_sales = st.number_input(
            "Average Monthly Card Sales ($)",
            min_value=0.0,
            value=10000.0,
            step=1000.0,
            help="Average monthly credit card sales (for MCA qualification)"
        )

        collateral_value = st.number_input(
            "Collateral Value ($)",
            min_value=0.0,
            value=0.0,
            step=10000.0,
            help="Value of assets you can use as collateral (optional)"
        )

        equipment_cost = st.number_input(
            "Equipment Cost ($)",
            min_value=0.0,
            value=0.0,
            step=5000.0,
            help="Cost of equipment you plan to purchase (for equipment financing)"
        )

        # Evaluate button
        st.divider()
        evaluate_button = st.button("🔍 Check Loan Qualification", type="primary", use_container_width=True)

    # Main content area
    if evaluate_button:
        # Create business profile
        profile = BusinessProfile(
            annual_revenue=annual_revenue,
            time_in_business_months=time_in_business,
            credit_score=credit_score,
            monthly_revenue=monthly_revenue,
            existing_debt=existing_debt,
            industry=industry,
            collateral_value=collateral_value,
            equipment_cost=equipment_cost,
            average_monthly_sales=average_monthly_sales
        )

        # Evaluate qualifications
        qualifier = LoanQualifier()
        results = qualifier.evaluate_all(profile)

        # Display summary
        qualified_count = sum(1 for r in results if r.qualified)

        st.header("📈 Qualification Results")

        if qualified_count == 0:
            st.warning(f"""
            ### You don't currently qualify for any of the evaluated loan types.

            Don't worry! Review the recommendations below for each loan type to understand
            what you can do to improve your qualification chances.
            """)
        elif qualified_count == len(results):
            st.success(f"""
            ### Congratulations! You qualify for all {len(results)} loan types!

            Review the details below to determine which loan type best fits your business needs.
            """)
        else:
            st.info(f"""
            ### You qualify for {qualified_count} out of {len(results)} loan types.

            Review the details below to see your options and recommendations.
            """)

        st.divider()

        # Create tabs for different views
        tab1, tab2 = st.tabs(["📊 All Loan Types", "✅ Qualified Only"])

        with tab1:
            st.subheader("All Loan Types")
            for qualification in results:
                display_qualification_card(qualification)

        with tab2:
            qualified_loans = [q for q in results if q.qualified]
            if qualified_loans:
                st.subheader(f"You Qualify for {len(qualified_loans)} Loan Type(s)")
                for qualification in qualified_loans:
                    display_qualification_card(qualification)
            else:
                st.info("No loan types qualified. Check the 'All Loan Types' tab for recommendations.")

        # Additional guidance section
        st.divider()
        st.header("📚 Next Steps")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("""
            ### If You Qualify:
            1. **Compare rates** from multiple lenders
            2. **Prepare documentation**: Financial statements, tax returns, business plan
            3. **Check requirements** for each specific lender
            4. **Consider terms** carefully before accepting
            5. **Consult** with a financial advisor
            """)

        with col2:
            st.markdown("""
            ### If You Don't Qualify:
            1. **Review recommendations** for each loan type above
            2. **Improve credit score** by paying bills on time
            3. **Build business history** and demonstrate growth
            4. **Reduce existing debt** when possible
            5. **Consider alternative options** like microloans or grants
            """)

        st.divider()
        st.info("""
        **Disclaimer:** This tool provides estimated qualification based on general criteria.
        Actual qualification, loan amounts, and rates vary by lender and specific circumstances.
        Consult with lenders directly for accurate quotes and terms.
        """)

    else:
        # Initial state - show welcome message
        st.info("""
        ### 👈 Get Started

        Enter your business information in the sidebar and click
        **"Check Loan Qualification"** to see which loan types you may qualify for.

        This tool evaluates your business against standard qualification criteria for:
        - SBA Loans
        - Merchant Cash Advance (MCA)
        - Business Line of Credit
        - Equipment Financing
        """)

        # Show example scenarios
        st.subheader("📖 Example Scenarios")

        col1, col2 = st.columns(2)

        with col1:
            with st.expander("🏪 Retail Business Example"):
                st.markdown("""
                - **Annual Revenue**: $250,000
                - **Monthly Revenue**: $20,000
                - **Time in Business**: 36 months
                - **Credit Score**: 720
                - **Existing Debt**: $30,000

                **Likely Qualifies For:**
                - ✅ SBA Loan
                - ✅ Line of Credit
                - ✅ MCA (if needed)
                """)

        with col2:
            with st.expander("🍕 Restaurant Example"):
                st.markdown("""
                - **Annual Revenue**: $180,000
                - **Monthly Revenue**: $15,000
                - **Time in Business**: 18 months
                - **Credit Score**: 650
                - **Existing Debt**: $20,000

                **Likely Qualifies For:**
                - ✅ Line of Credit
                - ✅ MCA
                - ⚠️ SBA (borderline - may need cosigner)
                """)


if __name__ == "__main__":
    main()
