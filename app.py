import streamlit as st
import time
import matplotlib.pyplot as plt

from model import predict_price
from logic import get_decision
from utils import load_data, process_data

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="AI Stock System", layout="wide")

# ---------------- ADVANCED CSS ----------------
st.markdown("""
<style>

/* BACKGROUND ANIMATION */
.stApp {
    background: linear-gradient(-45deg, #0f2027, #203a43, #2c5364, #000000);
    background-size: 400% 400%;
    animation: gradientBG 12s ease infinite;
    color: white;
}

@keyframes gradientBG {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
}

/* TITLE */
h1 {
    text-align: center;
    font-size: 44px;
    font-weight: bold;
    animation: fadeSlide 1.2s ease;
}

/* CARD */
.card {
    position: relative;
    background: rgba(255,255,255,0.07);
    border-radius: 20px;
    padding: 25px;
    backdrop-filter: blur(15px);
    overflow: hidden;
    transition: all 0.5s ease;
    transform-style: preserve-3d;
    animation: fadeUp 1s ease;
    margin-bottom: 20px;
}

/* GLOW BORDER */
.card::before {
    content: "";
    position: absolute;
    inset: -2px;
    border-radius: 20px;
    background: linear-gradient(45deg, #ff512f, #dd2476, #00c6ff, #0072ff);
    z-index: -1;
    opacity: 0.6;
    filter: blur(10px);
}

/* HOVER EFFECT */
.card:hover {
    transform: translateY(-12px) scale(1.03) rotateX(4deg) rotateY(4deg);
    box-shadow: 0 20px 40px rgba(0,0,0,0.6);
}

/* SHINE EFFECT */
.card::after {
    content: "";
    position: absolute;
    top: -120%;
    left: -50%;
    width: 200%;
    height: 200%;
    background: linear-gradient(120deg, transparent, rgba(255,255,255,0.2), transparent);
    transform: rotate(25deg);
    transition: 0.6s;
}

.card:hover::after {
    top: 120%;
}

/* BUTTON */
div.stButton > button {
    background: linear-gradient(90deg, #00c6ff, #0072ff);
    border: none;
    color: white;
    border-radius: 12px;
    height: 55px;
    font-size: 18px;
    font-weight: bold;
    transition: 0.3s;
}

div.stButton > button:hover {
    transform: scale(1.08);
    box-shadow: 0 0 20px #00c6ff;
}

/* INPUT */
input {
    border-radius: 10px !important;
}

/* ANIMATIONS */
@keyframes fadeUp {
    from {
        opacity: 0;
        transform: translateY(40px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes fadeSlide {
    from {
        opacity: 0;
        transform: translateX(-40px);
    }
    to {
        opacity: 1;
        transform: translateX(0);
    }
}

</style>
""", unsafe_allow_html=True)







# ---------------- TITLE ----------------
st.title("🚀 AI Stock Intelligence System")
st.caption("Loss Prevention + ML Prediction")

# ---------------- INPUT ----------------
col1, col2 = st.columns(2)

with col1:
    stock = st.text_input("📌 Stock Symbol (Example: TCS.NS)")
with col2:
    buy_price = st.number_input("💰 Buy Price", min_value=0.0)

# ---------------- BUTTON ----------------
if st.button("🔍 Analyze"):

    if stock == "":
        st.warning("⚠ Enter stock name")
    else:
        with st.spinner("🤖 AI is analyzing..."):
            time.sleep(1.5)

        data = load_data(stock)

        if data.empty:
            st.error("❌ Invalid stock !!")
        else:
            close_series, current_price, ma20 = process_data(data)

            # -------- DECISION --------
            decision, reason, loss = get_decision(current_price, ma20, buy_price)

            # -------- PREDICTION --------
            predicted_price, mse = predict_price(close_series, window=5)

            confidence = abs(predicted_price - current_price) / current_price * 100

            # -------- METRIC CARDS --------
            col1, col2, col3 = st.columns(3)

            col1.markdown(f'''
                <div class="card">
                    📊 <b>Current Price</b><br>
                    ₹{current_price:.2f}
                </div>
            ''', unsafe_allow_html=True)

            col2.markdown(f'''
                <div class="card">
                    📉 <b>MA20</b><br>
                    ₹{ma20:.2f}
                </div>
            ''', unsafe_allow_html=True)

            col3.markdown(f'''
                <div class="card">
                    🎯 <b>Confidence</b><br>
                    {confidence:.2f}%
                </div>
            ''', unsafe_allow_html=True)

            # -------- STOCK INFO --------
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.subheader("📊 Stock Info")
            st.write(f"Current Price: ₹{current_price:.2f}")
            st.write(f"Moving Average (MA20): ₹{ma20:.2f}")
            st.markdown('</div>', unsafe_allow_html=True)

            # -------- DECISION --------
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.subheader("🧠 Decision")
            st.write(decision)
            st.write(f"Reason: {reason}")

            if loss > 0:
                st.warning(f"⚠ Loss: {loss:.2f}%")

            st.markdown('</div>', unsafe_allow_html=True)

            # -------- ML PREDICTION --------
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.subheader("🤖 ML Prediction")

            st.write(f"Next Price: ₹{predicted_price:.2f}")
            st.write(f"Model Error (MSE): {mse:.2f}")

            if predicted_price > current_price:
                st.success("📈 Expected Rise")
            else:
                st.error("📉 Expected Fall")

            st.info(f"Confidence Score: {confidence:.2f}%")

            st.markdown('</div>', unsafe_allow_html=True)

            # -------- GRAPH --------
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.subheader("📉 Price Chart (Last 90 Days)")

            recent_data = close_series.tail(90)

            plt.figure(figsize=(10, 4))
            plt.plot(recent_data.index, recent_data, label="Price")
            plt.plot(recent_data.index, recent_data.rolling(20).mean(), label="MA20")

            plt.scatter(recent_data.index[-1], predicted_price, label="Prediction")

            plt.xticks(rotation=45)
            plt.legend()
            plt.tight_layout()

            st.pyplot(plt)

            st.markdown('</div>', unsafe_allow_html=True)