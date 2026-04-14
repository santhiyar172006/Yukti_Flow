import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="YuktiFlow", page_icon="📈", layout="wide")

# ---------------- AUTHENTICATION ----------------


if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

USERNAME = "admin"
PASSWORD = "1234"

st.markdown("""
<style>
.auth-bg {
    background: linear-gradient(135deg, #ff6a00, #ee0979, #00c9ff);
    padding: 60px 0;
}
.auth-card {
    max-width: 450px;
    margin: auto;
    background: white;
    padding: 35px;
    border-radius: 20px;
    box-shadow: 0 20px 50px rgba(0,0,0,0.2);
    text-align: center;
}
.auth-title {
    font-size: 32px;
    font-weight: bold;
    color: #1f3c88;
    margin-bottom: 10px;
}
.auth-subtitle {
    font-size: 14px;
    color: #555;
    margin-bottom: 25px;
}
.auth-input {
    margin-bottom: 15px;
}
.auth-footer {
    margin-top: 20px;
    font-size: 13px;
    color: #777;
}
.stButton > button {
    width: 100%;
    border-radius: 12px;
    background: linear-gradient(90deg, #ff6a00, #ee0979);
    color: white;
    font-weight: bold;
    padding: 10px;
    border: none;
}
</style>
""", unsafe_allow_html=True)

def login():
    st.markdown('<div class="auth-bg">', unsafe_allow_html=True)

    st.markdown("""
    <div class="auth-card">
        <div class="auth-title">YuktiFlow 🔐</div>
        <div class="auth-subtitle">
            Smart decisions start here. Login to continue.
        </div>
    """, unsafe_allow_html=True)

    username = st.text_input("Username", key="user")
    password = st.text_input("Password", type="password", key="pass")

    if st.button("Login"):
        if username == USERNAME and password == PASSWORD:
            st.session_state.authenticated = True
            st.success("Login successful")
            st.rerun()
        else:
            st.error("Invalid username or password")

    st.markdown("""
        <div class="auth-footer">
            Built for smarter business decisions 🚀
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

if not st.session_state.authenticated:
    login()
    st.stop()


# ---------------- END AUTHENTICATION ----------------

# Logout button
col_logout = st.columns([6, 1])[1]
with col_logout:
    if st.button("Logout"):
        st.session_state.authenticated = False
        st.rerun()

# ---------------- UI STYLE ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f172a 0%, #1d4ed8 45%, #06b6d4 100%);
    color: white;
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}
.hero-card {
    background: rgba(255,255,255,0.12);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255,255,255,0.18);
    border-radius: 24px;
    padding: 2rem;
    box-shadow: 0 12px 30px rgba(0,0,0,0.18);
    margin-bottom: 1.5rem;
}
.info-card {
    background: rgba(255,255,255,0.95);
    color: #111827;
    border-radius: 20px;
    padding: 1.2rem;
    box-shadow: 0 10px 24px rgba(0,0,0,0.12);
    margin-bottom: 1rem;
}
.result-card {
    background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%);
    color: #111827;
    border-left: 8px solid #2563eb;
    border-radius: 18px;
    padding: 1rem 1.2rem;
    box-shadow: 0 8px 22px rgba(0,0,0,0.12);
    margin-bottom: 0.8rem;
}
.top-action {
    background: linear-gradient(135deg, #f59e0b 0%, #ef4444 100%);
    color: white;
    border-radius: 20px;
    padding: 1.2rem;
    box-shadow: 0 10px 24px rgba(0,0,0,0.2);
    margin-bottom: 1rem;
}
.small-card {
    background: rgba(255,255,255,0.95);
    color: #111827;
    border-radius: 16px;
    padding: 1rem;
    box-shadow: 0 8px 18px rgba(0,0,0,0.1);
    text-align: center;
}
.section-title {
    font-size: 1.6rem;
    font-weight: 700;
    margin-bottom: 0.8rem;
}
.priority-high {
    color: #dc2626;
    font-weight: 700;
}
.priority-medium {
    color: #d97706;
    font-weight: 700;
}
.priority-low {
    color: #059669;
    font-weight: 700;
}
.stButton > button {
    width: 100%;
    border: none;
    border-radius: 14px;
    background: linear-gradient(90deg, #2563eb, #06b6d4);
    color: white;
    padding: 0.8rem 1rem;
    font-size: 1rem;
    font-weight: 700;
    box-shadow: 0 10px 20px rgba(37, 99, 235, 0.35);
}
.stTextInput > div > div > input,
.stNumberInput input {
    border-radius: 12px !important;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero-card">
    <h1 style="margin-bottom:0.2rem;">YuktiFlow</h1>
    <h3 style="margin-top:0; font-weight:500;">Smart decisions, seamless flow</h3>
    <p style="font-size:1.05rem; line-height:1.8;">
        YuktiFlow is a smart decision assistant for shop owners. It takes simple business inputs like
        product sales, stock levels, and customer feedback, then turns them into clear business actions.
        Instead of manually guessing what to do next, owners get instant recommendations such as
        restocking fast-moving products, discounting slow-moving stock, or adjusting pricing based on demand.
    </p>
    <p style="font-size:1.02rem; line-height:1.8;">
        This helps small businesses reduce losses, improve efficiency, and make better daily decisions with confidence.
    </p>
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("""
    <div class="small-card">
        <h3>📦 Inventory Focus</h3>
        <p>Identifies stock shortages and overstock risks quickly.</p>
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown("""
    <div class="small-card">
        <h3>💡 Smart Suggestions</h3>
        <p>Recommends actions like restock, discount, or price changes.</p>
    </div>
    """, unsafe_allow_html=True)
with col3:
    st.markdown("""
    <div class="small-card">
        <h3>📊 Visual Insights</h3>
        <p>Shows business condition clearly with attractive graphs.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<div class='section-title'>Enter Product Details</div>", unsafe_allow_html=True)

left, right = st.columns([1, 1])

with left:
    product = st.text_input("Product Name", placeholder="Enter product name")
    sold = st.number_input("Units Sold", min_value=0, value=0, step=1)
    stock = st.number_input("Stock Left", min_value=0, value=0, step=1)

with right:
    feedback = st.text_input("Customer Feedback", placeholder="Example: expensive / good / slow moving")
    price = st.number_input("Current Price (optional)", min_value=0.0, value=0.0, step=1.0)
    cost = st.number_input("Cost Price (optional)", min_value=0.0, value=0.0, step=1.0)

analyze = st.button("Analyze Business Decision")

if analyze:
    recommendations = []
    priorities = []
    reasons = []
    insights = []

    if sold > 30 and stock < 10:
        recommendations.append(f"Restock {product} immediately")
        priorities.append("High")
        reasons.append("Demand is high while stock is very low, which may lead to stockout.")
        insights.append("🔥 High demand detected")

    if sold < 10 and stock > 50:
        recommendations.append(f"Apply discount on {product}")
        priorities.append("Medium")
        reasons.append("Sales are low but inventory is high, indicating overstock.")
        insights.append("⚠️ Overstock warning")

    if sold > 50:
        recommendations.append(f"Increase price of {product} by 5%")
        priorities.append("Medium")
        reasons.append("The product is selling very strongly, so a small price increase may improve profit.")
        insights.append("📈 Strong sales momentum")

    if "expensive" in feedback.lower():
        recommendations.append(f"Consider reducing price of {product}")
        priorities.append("Medium")
        reasons.append("Customer feedback suggests the current price may be too high.")
        insights.append("🗣️ Pricing issue identified")

    if "good" in feedback.lower():
        insights.append("✅ Positive customer response")

    if not recommendations:
        recommendations.append("No major issue detected")
        priorities.append("Low")
        reasons.append("Current sales, stock, and feedback do not indicate an urgent business problem.")
        insights.append("🟢 Business is stable")

    result_df = pd.DataFrame({
        "Recommendation": recommendations,
        "Priority": priorities,
        "Reason": reasons
    })

    priority_order = {"High": 3, "Medium": 2, "Low": 1}
    result_df["PriorityScore"] = result_df["Priority"].map(priority_order)
    top_row = result_df.sort_values("PriorityScore", ascending=False).iloc[0]

    st.markdown("<br>", unsafe_allow_html=True)

    summary1, summary2, summary3 = st.columns(3)
    with summary1:
        st.metric("Product", product if product else "N/A")
    with summary2:
        st.metric("Recommendations", len(recommendations))
    with summary3:
        demand_status = "High" if sold > 30 else "Low/Moderate"
        st.metric("Demand Status", demand_status)

    st.markdown("<div class='section-title'>Business Summary</div>", unsafe_allow_html=True)
    for insight in insights:
        st.info(insight)

    st.markdown(f"""
    <div class="top-action">
        <h3 style="margin-top:0;">🔥 Top Action</h3>
        <h2 style="margin-bottom:0.3rem;">{top_row['Recommendation']}</h2>
        <p style="margin:0;"><strong>Priority:</strong> {top_row['Priority']} | <strong>Reason:</strong> {top_row['Reason']}</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<div class='section-title'>Recommendations</div>", unsafe_allow_html=True)

    for _, row in result_df.iterrows():
        priority_class = {
            "High": "priority-high",
            "Medium": "priority-medium",
            "Low": "priority-low"
        }[row["Priority"]]

        st.markdown(f"""
        <div class="result-card">
            <h4 style="margin-bottom:0.3rem;">💡 {row['Recommendation']}</h4>
            <p style="margin:0.2rem 0;"><strong>Reason:</strong> {row['Reason']}</p>
            <p style="margin:0;"><strong>Priority:</strong> <span class="{priority_class}">{row['Priority']}</span></p>
        </div>
        """, unsafe_allow_html=True)

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        compare_df = pd.DataFrame({
            "Category": ["Units Sold", "Stock Left"],
            "Value": [sold, stock]
        })
        fig1 = px.bar(
            compare_df,
            x="Category",
            y="Value",
            text="Value",
            color="Category",
            title="Sales vs Stock Overview",
            color_discrete_sequence=["#2563eb", "#f59e0b"]
        )
        fig1.update_traces(textposition="outside")
        fig1.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(color="#111827"),
            showlegend=False,
            title_x=0.2
        )
        st.plotly_chart(fig1, use_container_width=True)

    with chart_col2:
        priority_counts = result_df["Priority"].value_counts().reset_index()
        priority_counts.columns = ["Priority", "Count"]
        fig2 = px.pie(
            priority_counts,
            names="Priority",
            values="Count",
            title="Recommendation Priority Distribution",
            color="Priority",
            color_discrete_map={
                "High": "#ef4444",
                "Medium": "#f59e0b",
                "Low": "#10b981"
            }
        )
        fig2.update_layout(
            paper_bgcolor="white",
            font=dict(color="#111827"),
            title_x=0.15
        )
        st.plotly_chart(fig2, use_container_width=True)

    if price > 0 and cost > 0:
        margin = price - cost
        margin_df = pd.DataFrame({
            "Type": ["Cost Price", "Selling Price", "Profit Margin"],
            "Amount": [cost, price, margin]
        })
        fig3 = px.bar(
            margin_df,
            x="Type",
            y="Amount",
            color="Type",
            title="Price and Margin Insight",
            text="Amount",
            color_discrete_sequence=["#8b5cf6", "#06b6d4", "#22c55e"]
        )
        fig3.update_traces(textposition="outside")
        fig3.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(color="#111827"),
            showlegend=False,
            title_x=0.2
        )
        st.plotly_chart(fig3, use_container_width=True)

else:
    st.markdown("""
    <div class="info-card">
        <h3>How it works</h3>
        <p>
            Enter the product details, sales count, remaining stock, and customer feedback. YuktiFlow
            analyzes the input and gives visually clear recommendations to help shop owners take better
            business actions instantly.
        </p>
    </div>
    """, unsafe_allow_html=True)