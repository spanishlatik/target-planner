import math
import streamlit as st

st.set_page_config(page_title="Target Profit Planner", page_icon="💡", layout="wide")

# Temporary values from the mockup. Replace these with shared Calculator
# module values when the group integrates the application.
SELLING_PRICE = 100.00
UNIT_COST = 50.00
FIXED_EXPENSES = 10000.00
CURRENT_EXPECTED_UNITS = 500

st.markdown("""
<style>
.stApp { background:#fff; color:#171717; }
[data-testid="stHeader"] { background:transparent; }
.block-container { max-width:1050px; padding-top:1.35rem; padding-bottom:2rem; }

.top-nav {
    width:100%; min-height:48px; display:flex; align-items:center;
    justify-content:space-between; gap:10px; padding:8px 15px;
    margin:0 auto 22px auto; border-radius:28px; background:#f7f7f7;
    color:#555; font-size:12px; white-space:nowrap; box-sizing:border-box;
}
.top-nav .brand { color:#171717; font-weight:800; font-size:12px; }
.top-nav .nav-link { padding:8px 11px; border-radius:22px; }
.top-nav .active { color:#fff; background:#2878d7; padding:8px 13px; border-radius:22px; }
.top-nav .profile { color:#222; line-height:1.15; }
.top-nav .profile span { color:#888; font-size:10px; }

.page-title {
    color:#111; font-size:35px; line-height:1.15; font-weight:750;
    letter-spacing:-1.1px; margin:0 0 7px 0;
}
.page-subtitle { color:#777; font-size:12px; margin:0 0 30px 0; }

.st-key-input_card, .st-key-results_card {
    background:#f5f5f5; border-radius:17px; padding:20px 21px 18px 21px;
    min-height:250px; box-sizing:border-box;
}
.st-key-input_card h3, .st-key-results_card h3 {
    color:#111; font-size:17px; font-weight:750; margin:0 0 10px 0; padding:0;
}
div[data-testid="stNumberInput"] label { color:#666 !important; font-size:11px !important; }
div[data-testid="stNumberInput"] input {
    background:#fff !important; color:#222 !important; border:1px solid #eee !important;
    border-radius:18px !important; min-height:34px; font-size:12px;
}
div[data-testid="stNumberInput"] button { color:#555 !important; }

.section-caption { color:#777; font-size:11px; margin-top:18px; margin-bottom:10px; }
.business-line, .result-line {
    display:flex; align-items:center; justify-content:space-between;
    gap:10px; padding:5px 0; color:#666; font-size:11px;
}
.business-line strong, .result-line strong { color:#222; font-weight:650; white-space:nowrap; }

.results-heading { color:#111; font-size:17px; font-weight:750; margin:0 0 2px 0; }
.result-caption { color:#777; font-size:11px; margin-top:1px; }
.required-units { color:#315f91; font-size:27px; line-height:1.15; font-weight:500; margin:3px 0 7px 0; }

.target-summary {
    background:#484848; color:#fff; border-radius:0 0 17px 17px;
    padding:13px 17px 15px 17px; margin-top:-1px;
}
.target-summary-title { color:#fff; font-size:13px; font-weight:750; margin-bottom:6px; }
.target-summary-text { color:#eee; font-size:11px; line-height:1.45; margin:0; }
.note { color:#888; font-size:10px; margin-top:14px; }

@media (max-width:750px) {
    .top-nav { overflow-x:auto; justify-content:flex-start; }
    .page-title { font-size:29px; }
    .st-key-input_card, .st-key-results_card { min-height:auto; }
}
</style>
""", unsafe_allow_html=True)

# Navigation is visual only; other modules are not linked yet.
st.markdown("""
<div class="top-nav">
  <div class="brand">🔷 SMALL BUSINESS PROFIT...</div>
  <div class="nav-link">Dashboard</div>
  <div class="nav-link">Calculator</div>
  <div class="nav-link">What-if Analysis</div>
  <div class="active">Target Planner</div>
  <div class="nav-link">Summary</div>
  <div>🔍</div>
  <div class="profile">👤 &nbsp; <span>Hello!</span><br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[name]</div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="page-title">Target Profit Planner</div>
<div class="page-subtitle">Find out how much you need to sell to reach your desired goal.</div>
""", unsafe_allow_html=True)

# Center two compact cards, similar to the reference mockup.
_, left_column, right_column, _ = st.columns([0.55, 1.15, 1.15, 0.55], gap="small")

with left_column:
    with st.container(key="input_card"):
        st.markdown("<h3>Set your profit goal</h3>", unsafe_allow_html=True)
        target_profit = st.number_input(
            "Desired net profit (₱)", min_value=0.0, value=30000.0,
            step=1000.0, key="target_profit"
        )
        st.markdown(
            '<div class="section-caption">Based on your current calculator inputs</div>',
            unsafe_allow_html=True
        )
        st.markdown(f"""
        <div class="business-line"><span>Selling price</span><strong>₱{SELLING_PRICE:,.0f}</strong></div>
        <div class="business-line"><span>Unit cost</span><strong>₱{UNIT_COST:,.0f}</strong></div>
        <div class="business-line"><span>Fixed Expenses</span><strong>₱{FIXED_EXPENSES:,.0f}</strong></div>
        """, unsafe_allow_html=True)

# Target-profit calculation. Round UP to the next whole unit.
contribution_margin = SELLING_PRICE - UNIT_COST

if contribution_margin <= 0:
    required_units = None
    required_revenue = None
    additional_units = None
    summary = (
        "The selling price must be greater than the unit cost to generate "
        "a positive contribution margin. Please review the business inputs."
    )
else:
    required_units = math.ceil((FIXED_EXPENSES + target_profit) / contribution_margin)
    required_revenue = required_units * SELLING_PRICE
    additional_units = max(0, required_units - CURRENT_EXPECTED_UNITS)

    if additional_units > 0:
        summary = (
            f"To reach your ₱{target_profit:,.0f} target profit, you need to "
            f"sell {required_units:,} units. This is {additional_units:,} "
            "units more than your current sales estimate."
        )
    else:
        summary = (
            f"Your current expected sales of {CURRENT_EXPECTED_UNITS:,} units "
            f"are enough to meet your ₱{target_profit:,.0f} target profit. "
            f"You need {required_units:,} units to reach the target."
        )

with right_column:
    with st.container(key="results_card"):
        st.markdown('<div class="results-heading">Your target results</div>', unsafe_allow_html=True)
        st.markdown('<div class="result-caption">Required sales quantity</div>', unsafe_allow_html=True)

        if required_units is None:
            units_display, revenue_display, additional_display = "N/A", "N/A", "N/A"
        else:
            units_display = f"{required_units:,} units"
            revenue_display = f"₱{required_revenue:,.0f}"
            additional_display = f"{additional_units:,} units"

        st.markdown(f'<div class="required-units">{units_display}</div>', unsafe_allow_html=True)
        st.markdown(f"""
        <div class="result-line"><span>Required revenue</span><strong>{revenue_display}</strong></div>
        <div class="result-line"><span>Current expected units</span><strong>{CURRENT_EXPECTED_UNITS:,} units</strong></div>
        <div class="result-line"><span>Additional units needed</span><strong>{additional_display}</strong></div>
        """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="target-summary">
      <div class="target-summary-title">💡 Target Summary</div>
      <p class="target-summary-text">{summary}</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown(
    '<div class="note">Note: Results are estimates based on the business inputs shown. '
    'Actual profit may vary depending on actual costs and sales.</div>',
    unsafe_allow_html=True
)
