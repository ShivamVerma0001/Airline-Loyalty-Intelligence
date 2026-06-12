import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Loyalty Command Center",
    page_icon="📊",
    layout="wide"
)


df = pd.read_csv("modeling_df.csv")


st.sidebar.title("📊 Loyalty Command Center")

page = st.sidebar.radio(
    "Navigation",
    [
        "Business Overview",
        "Portfolio Explorer",
        "Churn Intelligence",
        "Member Intelligence",
        "Strategy Planner"
    ]
)

portfolio_names = {
    1: "Elite Flyers",
    2: "Growth Travelers",
    0: "Dormant Members"
}

if page == "Business Overview":

    st.header("📊 Loyalty Command Center")

    st.markdown("""
    This dashboard helps airline managers understand
    customer loyalty behavior, identify valuable customer
    portfolios, and support retention planning.
    """)

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Members",
        len(df)
    )

    c2.metric(
        "Average CLV",
        round(df["CLV"].mean(), 2)
    )

    c3.metric(
        "Average Flights",
        round(df["Total Flights"].mean(), 2)
    )

    c4.metric(
        "Average Distance",
        round(df["Distance"].mean(), 2)
    )

    st.divider()

    st.subheader("Business Highlights")

    st.success("""
    • Three customer portfolios were identified.

    • Elite Flyers generate the highest loyalty value.

    • Growth Travelers represent expansion opportunities.

    • Dormant Members require re-engagement initiatives.

    • Logistic Regression was used for churn prediction.
    """)

elif page == "Portfolio Explorer":

    st.header("📂 Portfolio Explorer")

    segment = st.selectbox(
        "Select Portfolio",
        [1, 2, 0]
    )

    portfolio_names = {
        1: "Elite Flyers",
        2: "Growth Travelers",
        0: "Dormant Members"
    }

    st.subheader(portfolio_names[segment])

    seg_df = df[df["Cluster"] == segment]

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Members",
        len(seg_df)
    )

    c2.metric(
        "Average CLV",
        round(seg_df["CLV"].mean(), 2)
    )

    c3.metric(
        "Average Flights",
        round(seg_df["Total Flights"].mean(), 2)
    )

    c4.metric(
        "Average Distance",
        round(seg_df["Distance"].mean(), 2)
    )

    st.divider()


    if segment == 1:

         st.success("""
         Elite Flyers are the airline's most valuable customers.
         They generate the highest travel activity, loyalty participation,
         and customer lifetime value.
         """)

    elif segment == 2:

        st.info("""
        Growth Travelers demonstrate moderate engagement and represent
        a strong opportunity for future revenue growth.
        """)

    else:

       st.warning("""
       Dormant Members show minimal recent activity and require
       targeted re-engagement strategies.
       """)



       st.subheader("Sample Members")

       st.dataframe(
        seg_df.head(20)
         )




elif page == "Churn Intelligence":

    st.header("⚠️ Churn Intelligence")

    st.markdown("""
    This section summarizes the customer churn prediction model.

    Logistic Regression was selected because of its simplicity,
    interpretability, and ability to provide churn probabilities.
    """)

    c1, c2, c3 = st.columns(3)

    c1.metric("Accuracy", "79.33%")
    c2.metric("Precision", "50.10%")
    c3.metric("Recall", "73.20%")

    c4, c5 = st.columns(2)

    c4.metric("F1 Score", "59.48%")
    c5.metric("ROC-AUC", "84.80%")

    st.divider()

    st.subheader("Model Strategy")

    st.info("""
    Threshold tuning was applied at 0.44 to improve recall.

    The objective was to identify as many potentially
    disengaging customers as possible, enabling early
    intervention through targeted loyalty campaigns.
    """)

    st.divider()

    st.subheader("Business Interpretation")

    st.success("""
    • Customers predicted as high-risk can be prioritized for retention.

    • Marketing resources can be allocated more efficiently.

    • Loyalty incentives can be targeted toward vulnerable customers.

    • Early intervention helps reduce customer attrition.
    """)



elif page == "Member Intelligence":

    st.header("👤 Member Intelligence")

    loyalty_number = st.number_input(
        "Enter Loyalty Number",
        step=1
    )

    result = df[df["Loyalty Number"] == loyalty_number]

    if not result.empty:

        row = result.iloc[0]

        st.success("Member Found")

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "CLV",
            round(row["CLV"], 2)
        )

        c2.metric(
            "Flights",
            row["Total Flights"]
        )

        c3.metric(
            "Distance",
            round(row["Distance"], 2)
        )

        st.divider()

        portfolio_names = {
            1: "Elite Flyers",
            2: "Growth Travelers",
            0: "Dormant Members"
        }

        st.write(
            "**Portfolio:**",
            portfolio_names[row["Cluster"]]
        )

        st.write(
            "**Points Accumulated:**",
            round(row["Points Accumulated"], 2)
        )

        st.write(
            "**Points Redeemed:**",
            round(row["Points Redeemed"], 2)
        )

        st.write(
            "**Redemption Rate:**",
            round(row["Redemption_Rate"], 4)
        )

    else:

        st.warning("No matching member found.")





elif page == "Strategy Planner":

    st.header("🎯 Strategy Planner")

    portfolio = st.selectbox(
        "Select Customer Portfolio",
        [
            "Elite Flyers",
            "Growth Travelers",
            "Dormant Members"
        ]
    )

    if portfolio == "Elite Flyers":

        st.success("✈️ Elite Flyers")

        st.markdown("""
        ### Strategic Objective
        Preserve loyalty and maximize customer lifetime value.

        ### Recommended Actions

        **Premium Experience Program**
        - Airport lounge access
        - Priority boarding
        - Fast-track services

        **Personalized Travel Offers**
        - Destination recommendations
        - Premium travel bundles

        **Tier Advancement Benefits**
        - Accelerated tier progression
        - Bonus loyalty points

        ### Expected Outcome
        Increased loyalty retention and higher revenue contribution.
        """)

    elif portfolio == "Growth Travelers":

        st.info("📈 Growth Travelers")

        st.markdown("""
        ### Strategic Objective
        Increase engagement and encourage more frequent travel.

        ### Recommended Actions

        **Flight Milestone Rewards**
        - Reward repeat bookings
        - Loyalty bonus campaigns

        **Cross-Selling Opportunities**
        - Hotel partnerships
        - Vacation packages

        **Tier Progress Notifications**
        - Progress tracking
        - Upgrade reminders

        ### Expected Outcome
        Conversion into higher-value customer portfolios.
        """)

    else:

        st.warning("💤 Dormant Members")

        st.markdown("""
        ### Strategic Objective
        Re-engage inactive members and reduce churn.

        ### Recommended Actions

        **Reactivation Campaign**
        - Welcome-back offers
        - Bonus miles incentives

        **Personalized Outreach**
        - Email campaigns
        - Loyalty reminders

        **Limited-Time Promotions**
        - Discount vouchers
        - Seasonal offers

        ### Expected Outcome
        Improved engagement and reduced customer attrition.
        """)

