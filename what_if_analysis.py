import streamlit as st

st.set_page_config(
    page_title="What-if Analysis",
    layout="wide"
)

# CSS DESIGN
st.markdown("""
<style>
.stApp {
    background-color: white;
    color: #111111;
}

.stNumberInput label {
    color: #111111 !important;
}

h1 {
    font-size: 45px !important;
    font-weight: 700 !important;
}

.setup-card {
    background: #f5f5f5;
    padding: 25px;
    border-radius: 20px;
}

.result-card {
    background: #f5f5f5;
    padding: 18px;
    border-radius: 18px;
    min-height: 115px;
}

.result-number {
    color: #0758d5;
    font-size: 34px;
    font-weight: 800;
}

.difference-card {
    background: #dceaff;
    padding: 18px;
    border-radius: 18px;
}

.insight-card {
    background: #484848;
    color: white;
    padding: 20px;
    border-radius: 18px;
}

.insight-card p {
    color: white;
}

</style>
""", unsafe_allow_html=True)


# TITLE
st.title("What-if Analysis")
st.write("Experiment with different decisions.")


# FIXED COST
FIXED_COSTS = 10000

left, right = st.columns([1.5, 1])

with left:
    current_col, new_col = st.columns([1, 1])

    # CURRENT SET-UP
    with current_col:
        with st.container(border=True):
            st.title("Current Set-up")

            current_price = st.number_input(
                "Current selling price (₱)",
                min_value=0.0,
                value=None,
                key="current_price"
            )

            current_cost = st.number_input(
                "Current cost per Unit (₱)",
                min_value=0.0,
                value=None,
                key="current_cost"
            )

            current_sales = st.number_input(
                "Sales (Units)",
                min_value=0,
                value=None,
                key="current_sales"
            )

    # NEW SET-UP
    with new_col:
        with st.container(border=True):
            st.title("New Set-up")

            new_price = st.number_input(
                "New selling price (₱)",
                min_value=0.0,
                value=None,
                key="new_price"
            )

            new_cost = st.number_input(
                "New cost per Unit (₱)",
                min_value=0.0,
                value=None,
                key="new_cost"
            )

            new_sales = st.number_input(
                "Expected sales (Units)",
                min_value=0,
                value=None,
                key="new_sales"
            )

# CALCULATIONS

current_profit = (
    (current_price - current_cost) * current_sales
) - FIXED_COSTS

new_profit = (
    (new_price - new_cost) * new_sales
) - FIXED_COSTS

difference = new_profit - current_profit


# BREAK EVEN

current_contribution = current_price - current_cost
new_contribution = new_price - new_cost

current_be = (
    round(FIXED_COSTS / current_contribution + 0.999999)
    if current_contribution > 0 else None
)

new_be = (
    round(FIXED_COSTS / new_contribution + 0.999999)
    if new_contribution > 0 else None
)


# RESULTS SECTION

with right:

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            f"""
            <div class="result-card">
                <b>Current Set-up</b><br>
                <small>Projected profit</small>
                <div class="result-number">
                    ₱{current_profit:,.0f}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            f"""
            <div class="result-card">
                <b>New Set-up</b><br>
                <small>Projected profit</small>
                <div class="result-number">
                    ₱{new_profit:,.0f}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.write("")

    # PROFIT DIFFERENCE

    if difference > 0:
        description = "The proposed setup improves projected profit."
    elif difference < 0:
        description = "The proposed setup decreases projected profit."
    else:
        description = "Both setups have the same projected profit."

    st.markdown(
        f"""
        <div class="difference-card">
            <b>Profit difference</b>
            <div class="result-number">
                {"+" if difference > 0 else ""}₱{difference:,.0f}
            </div>
            {description}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    # ANALYSIS INSIGHT

    if difference > 0:
        insight = (
            f"Based on your entered inputs, the proposed setup "
            f"produces ₱{difference:,.0f} more profit "
            "than the current setup."
        )

    elif difference < 0:
        insight = (
            f"The proposed setup produces ₱{abs(difference):,.0f} "
            "less profit than the current setup."
        )

    else:
        insight = "Both setups produce the same projected profit."

    st.markdown(
        f"""
        <div class="insight-card">
            <h3>💡 Analysis Insight</h3>
            <p>{insight}</p>
            <small>
                Note: Actual profit may vary depending on
                customer demand and actual sales.
            </small>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    # BREAK EVEN

    be1, be2 = st.columns(2)

    with be1:
        st.markdown(
            f"""
            <div class="result-card">
                <b>Current Break-Even</b>
                <div class="result-number">
                    {current_be if current_be is not None else "N/A"}
                </div>
                <small>Units</small>
            </div>
            """,
            unsafe_allow_html=True
        )

    with be2:
        st.markdown(
            f"""
            <div class="result-card">
                <b>New Break-Even</b>
                <div class="result-number">
                    {new_be if new_be is not None else "N/A"}
                </div>
                <small>Units</small>
            </div>
            """,
            unsafe_allow_html=True
        )