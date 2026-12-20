import math
import streamlit as st

# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------
st.set_page_config(
    page_title="Target Profit Planner",
    page_icon="💡",
    layout="wide"
)

# ---------------------------------------------------------
# CURRENT BUSINESS INPUTS
# These values are placeholders based on the UI mockup.
# Once the Calculator module is integrated, these values
# can be replaced with values shared by the main application.
# ---------------------------------------------------------
SELLING_PRICE = 100.00
UNIT_COST = 50.00
FIXED_EXPENSES = 10000.00
CURRENT_EXPECTED_UNITS = 500

# ---------------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------------
st.markdown("""
<style>
    .stApp {
        background-color: #ffffff;
        color: #171717;
    }

    [data-testid="stHeader"] {
        background: rgba(255, 255, 255, 0);
    }

    .block-container {
        max-width: 1120px;
        padding-top: 1.5rem;
        padding-bottom: 3rem;
    }

    h1 {
        color: #111111;
        font-size: 2.5rem !important;
        font-weight: 750 !important;
        letter-spacing: -1.2px;
        margin-bottom: 0.15rem !important;
    }

    .subtitle {
        color: #777777;
        font-size: 0.9rem;
        margin-bottom: 2.2rem;
    }

    .nav-bar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 12px;
        background: #f7f7f7;
        border-radius: 28px;
        padding: 12px 18px;
        margin-bottom: 28px;
        color: #555555;
        font-size: 0.82rem;
        white-space: nowrap;
    }

    .brand {
        color: #111111;
        font-weight: 800;
        font-size: 0.88rem;
    }

    .nav-item {
        padding: 8px 12px;
        border-radius: 20px;
    }

    .nav-active {
        background: #2878d7;
        color: white;
        padding: 8px 14px;
        border-radius: 20px;
    }

    .profile {
        color: #333333;
        line-height: 1.2;
    }

    .profile small {
        color: #888888;
    }

    .planner-card {
        background: #f5f5f5;
        border-radius: 18px;
        padding: 26px;
        min-height: 300px;
    }

    .planner-card h3 {
        color: #111111;
        font-size: 1.15rem;
        font-weight: 750;
        margin-top: 0;
        margin-bottom: 14px;
    }

    .input-caption {
        color: #777777;
        font-size: 0.82rem;
        margin-bottom: 6px;
    }

    .business-caption {
        color: #777777;
        font-size: 0.82rem;
        margin-top: 22px;
        margin-bottom: 14px;
    }

    .business-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        color: #666666;
        font-size: 0.88rem;
        padding: 6px 0;
    }

    .business-value {
        color: #222222;
        font-weight: 650;
    }

    .results-card {
        background: #f5f5f5;
        border-radius: 18px 18px 0 0;
        padding: 24px 24px 18px 24px;
    }

    .results-card h3 {
        color: #111111;
        font-size: 1.15rem;
        font-weight: 750;
        margin: 0;
    }

    .small-label {
        color: #777777;
        font-size: 0.8rem;
    }

    .big-result {
        color: #315f91;
        font-size: 2.25rem;
        line-height: 1.2;
        font-weight: 500;
        margin: 2px 0 8px 0;
    }

    .result-row {
        display: flex;
        justify-content: space-between;
        gap: 12px;
        color: #666666;
        font-size: 0.84rem;
        padding: 4px 0;
    }

    .result-value {
        color: #222222;
        font-weight: 650;
        white-space: nowrap;
    }

    .summary-card {
        background: #484848;
        color: #ffffff;
        border-radius: 0 0 18px 18px;
        padding: 17px 20px 20px 20px;
    }

    .summary-title {
        color: #ffffff;
        font-size: 0.98rem;
        font-weight: 750;
        margin-bottom: 8px;
    }

    .summary-text {
        color: #eeeeee;
        font-size: 0.82rem;
        line-height: 1.55;
        margin: 0;
    }

    div[data-testid="stNumberInput"] label {
        color: #555555 !important;
        font-size: 0.82rem !important;
    }

    div[data-testid="stNumberInput"] input {
        border-radius: 18px;
    }

    @media (max-width: 750px) {
        .nav-bar {
            overflow-x: auto;
            justify-content: flex-start;
        }

        h1 {
            font-size: 2rem !important;
        }

        .planner-card {
            padding: 20px;
        }
    }
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# NAVIGATION BAR
# These are visual navigation items for this standalone
# Target Planner module. They are not connected pages yet.
# ---------------------------------------------------------
st.markdown("""
<div class="nav-bar">
    <div class="brand">🔷 SMALL BUSINESS PROFIT...</div>
    <div class="nav-item">Dashboard</div>
    <div class="nav-item">Calculator</div>
    <div class="nav-item">What-if Analysis</div>
    <div class="nav-active">Target Planner</div>
    <div class="nav-item">Summary</div>
    <div>🔍</div>
    <div class="profile">👤 &nbsp; <small>Hello!</small><br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[name]</div>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# PAGE TITLE
# ---------------------------------------------------------
st.title("Target Profit Planner")
st.markdown(
    '<div class="subtitle">Find out how much you need to sell to reach your desired goal.</div>',
    unsafe_allow_html=True
)

# ---------------------------------------------------------
# TARGET PROFIT INPUT AND CALCULATIONS
# ---------------------------------------------------------
left_column, right_column = st.columns([1, 1], gap="large")

with left_column:
    st.markdown('<div class="planner-card">', unsafe_allow_html=True)
    st.markdown('<h3>Set your profit goal</h3>', unsafe_allow_html=True)

    target_profit = st.number_input(
        "Desired net profit (₱)",
        min_value=0.0,
        value=30000.0,
        step=1000.0,
        key="target_profit"
    )

    st.markdown(
        '<div class="business-caption">Based on your current calculator inputs</div>',
        unsafe_allow_html=True
    )

    st.markdown(f"""
        <div class="business-row">
            <span>Selling price</span>
            <span class="business-value">₱{SELLING_PRICE:,.2f}</span>
        </div>
        <div class="business-row">
            <span>Unit cost</span>
            <span class="business-value">₱{UNIT_COST:,.2f}</span>
        </div>
        <div class="business-row">
            <span>Fixed Expenses</span>
            <span class="business-value">₱{FIXED_EXPENSES:,.2f}</span>
        </div>
    """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------------------------------------------------
# TARGET PROFIT CALCULATIONS
# ---------------------------------------------------------
contribution_margin = SELLING_PRICE - UNIT_COST

if contribution_margin <= 0:
    required_units = None
    required_revenue = None
    additional_units = None
    summary = (
        "Your selling price must be greater than your unit cost "
        "to generate a positive contribution margin and calculate "
        "a target sales quantity."
    )
else:
    # Round UP because a business cannot sell a fraction of a unit.
    required_units = math.ceil(
        (FIXED_EXPENSES + target_profit) / contribution_margin
    )
    required_revenue = required_units * SELLING_PRICE
    additional_units = max(0, required_units - CURRENT_EXPECTED_UNITS)

    if additional_units > 0:
        summary = (
            f"To reach your ₱{target_profit:,.2f} target profit, "
            f"you need to sell {required_units:,} units. This is "
            f"{additional_units:,} units more than your current "
            f"sales estimate."
        )
    else:
        summary = (
            f"Your current expected sales of {CURRENT_EXPECTED_UNITS:,} "
            f"units are enough to meet your ₱{target_profit:,.2f} "
            f"target profit. You need {required_units:,} units to "
            f"reach the target."
        )

# ---------------------------------------------------------
# RESULTS DISPLAY
# ---------------------------------------------------------
with right_column:
    if required_units is None:
        result_units = "N/A"
        revenue_text = "N/A"
        additional_text = "N/A"
    else:
        result_units = f"{required_units:,} units"
        revenue_text = f"₱{required_revenue:,.2f}"
        additional_text = f"{additional_units:,} units"

    st.markdown(f"""
        <div class="results-card">
            <h3>Your target results</h3>
            <div class="small-label">Required sales quantity</div>
            <div class="big-result">{result_units}</div>

            <div class="result-row">
                <span>Required revenue</span>
                <span class="result-value">{revenue_text}</span>
            </div>
            <div class="result-row">
                <span>Current expected units</span>
                <span class="result-value">{CURRENT_EXPECTED_UNITS:,} units</span>
            </div>
            <div class="result-row">
                <span>Additional units needed</span>
                <span class="result-value">{additional_text}</span>
            </div>
        </div>

        <div class="summary-card">
            <div class="summary-title">💡 Target Summary</div>
            <p class="summary-text">{summary}</p>
        </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------------
# SMALL NOTE
# ---------------------------------------------------------
st.caption(
    "Note: Results are estimates based on the business inputs shown. "
    "Actual profit may vary depending on actual costs and sales."
)
