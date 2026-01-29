import streamlit as st

st.set_page_config(layout="centered")

st.markdown("""
<style>
.card {
    background-color: #f4f6f8;
    padding: 14px;
    border-radius: 16px;
    margin-bottom: 12px;
}
.stock {
    font-size: 18px;
    font-weight: bold;
}
.buy { color: green; font-weight: bold; }
.sell { color: red; font-weight: bold; }
.small { font-size: 13px; color: gray; }
</style>
""", unsafe_allow_html=True)

st.markdown("## 📊 Market Pulse")

st.markdown("### 💡 Breakout Beacon")
cols = st.columns(3)
stocks = ["KPITTECH", "ABB", "RVNL"]
signals = ["SELL", "BUY", "SELL"]

for col, s, sig in zip(cols, stocks, signals):
    with col:
        st.markdown(f"""
        <div class="card">
            <div class="stock">{s}</div>
            <div class="small">5 Min</div>
            <div class="{ 'buy' if sig=='BUY' else 'sell' }">{sig}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("### ⚡ Intraday Boost")
for s, r in [("ABB", "BUY"), ("DABUR", "SELL"), ("CANBK", "SELL")]:
    st.markdown(f"""
    <div class="card">
        <div class="stock">{s}</div>
        <div class="{ 'buy' if r=='BUY' else 'sell' }">{r}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("### 🟢 BUY STOCKS")
for s in ["RELIANCE", "HDFCBANK"]:
    st.markdown(f"""
    <div class="card">
        <div class="stock">{s}</div>
        <div class="buy">BUY</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("### 🔴 SELL STOCKS")
for s in ["TCS", "INFY"]:
    st.markdown(f"""
    <div class="card">
        <div class="stock">{s}</div>
        <div class="sell">SELL</div>
    </div>
    """, unsafe_allow_html=True)
