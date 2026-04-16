import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from textblob import TextBlob
from datetime import datetime

# ── Page Config ──────────────────────────────────────
st.set_page_config(
    page_title="Sentiment Analyzer",
    page_icon="🎭",
    layout="wide"
)

# ── Title ─────────────────────────────────────────────
st.title("🎭 Sentiment Analyzer")
st.markdown("**Built by Atharva Kadwe | BSc Computer Science @ BSBI Berlin**")
st.markdown("Analyze the sentiment of any text instantly using NLP!")
st.markdown("---")

# ── Function ──────────────────────────────────────────
def analyze_sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity

    if polarity > 0.1:
        sentiment = "Positive 😊"
        color = "#27AE60"
        emoji = "😊"
    elif polarity < -0.1:
        sentiment = "Negative 😞"
        color = "#E74C3C"
        emoji = "😞"
    else:
        sentiment = "Neutral 😐"
        color = "#F39C12"
        emoji = "😐"

    return polarity, subjectivity, sentiment, color, emoji

# ── Single Text Analysis ───────────────────────────────
st.subheader("📝 Analyze Single Text")

user_input = st.text_area(
    "Enter your text here:",
    placeholder="Type or paste any text, review, or comment...",
    height=150
)

if st.button("🔍 Analyze Sentiment", type="primary"):
    if user_input.strip() == "":
        st.warning("Please enter some text first!")
    else:
        polarity, subjectivity, sentiment, color, emoji = analyze_sentiment(user_input)

        st.markdown("---")
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("🎭 Sentiment", sentiment)

        with col2:
            st.metric("📊 Polarity Score",
                      f"{polarity:.3f}",
                      help="-1 = Very Negative, +1 = Very Positive")

        with col3:
            st.metric("🎯 Subjectivity",
                      f"{subjectivity:.3f}",
                      help="0 = Objective, 1 = Very Subjective")

        # Gauge Chart
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=polarity,
            domain={"x": [0, 1], "y": [0, 1]},
            title={"text": "Sentiment Polarity", "font": {"size": 20}},
            gauge={
                "axis": {"range": [-1, 1]},
                "bar": {"color": color},
                "steps": [
                    {"range": [-1, -0.1], "color": "#FADBD8"},
                    {"range": [-0.1, 0.1], "color": "#FDEBD0"},
                    {"range": [0.1, 1], "color": "#D5F5E3"},
                ],
                "threshold": {
                    "line": {"color": "black", "width": 4},
                    "thickness": 0.75,
                    "value": polarity
                }
            }
        ))
        st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# ── Bulk Analysis ─────────────────────────────────────
st.subheader("📊 Bulk Review Analyzer")
st.markdown("Paste multiple reviews — one per line:")

bulk_input = st.text_area(
    "Enter multiple reviews:",
    placeholder="""I love this product! Amazing quality.
The service was terrible. Very disappointed.
It was okay, nothing special.
Absolutely fantastic experience!
Could be better but not bad.""",
    height=200
)

if st.button("📈 Analyze All Reviews", type="primary"):
    if bulk_input.strip() == "":
        st.warning("Please enter some reviews first!")
    else:
        lines = [l.strip() for l in bulk_input.split("\n") if l.strip()]

        results = []
        for line in lines:
            polarity, subjectivity, sentiment, color, emoji = analyze_sentiment(line)
            results.append({
                "Review": line[:60] + "..." if len(line) > 60 else line,
                "Sentiment": sentiment,
                "Polarity": round(polarity, 3),
                "Subjectivity": round(subjectivity, 3)
            })

        df = pd.DataFrame(results)

        # Summary metrics
        col1, col2, col3, col4 = st.columns(4)
        positive = len(df[df["Sentiment"].str.contains("Positive")])
        negative = len(df[df["Sentiment"].str.contains("Negative")])
        neutral = len(df[df["Sentiment"].str.contains("Neutral")])

        with col1:
            st.metric("Total Reviews", len(df))
        with col2:
            st.metric("😊 Positive", positive)
        with col3:
            st.metric("😞 Negative", negative)
        with col4:
            st.metric("😐 Neutral", neutral)

        # Pie Chart
        fig_pie = px.pie(
            values=[positive, negative, neutral],
            names=["Positive", "Negative", "Neutral"],
            color_discrete_map={
                "Positive": "#27AE60",
                "Negative": "#E74C3C",
                "Neutral": "#F39C12"
            },
            title="Sentiment Distribution"
        )
        st.plotly_chart(fig_pie, use_container_width=True)

        # Bar Chart
        fig_bar = px.bar(
            df,
            x="Review",
            y="Polarity",
            color="Sentiment",
            color_discrete_map={
                "Positive 😊": "#27AE60",
                "Negative 😞": "#E74C3C",
                "Neutral 😐": "#F39C12"
            },
            title="Polarity Score Per Review"
        )
        st.plotly_chart(fig_bar, use_container_width=True)

        # Data Table
        st.subheader("📋 Detailed Results")
        st.dataframe(df, use_container_width=True)

st.markdown("---")

# ── Sample Reviews ────────────────────────────────────
st.subheader("💡 Try These Sample Reviews")

samples = {
    "⭐ Amazon Product Review": "This product is absolutely amazing! Best purchase I have ever made. Highly recommended!",
    "🍕 Restaurant Review": "The food was cold and the service was extremely slow. Very disappointing experience.",
    "📱 App Review": "The app works fine but could use some improvements. Nothing special but gets the job done.",
    "✈️ Travel Review": "Incredible trip! The hotel was luxurious and the staff were incredibly friendly and helpful.",
    "💼 Work Review": "The company culture is toxic and management does not care about employees at all."
}

for label, text in samples.items():
    if st.button(label):
        polarity, subjectivity, sentiment, color, emoji = analyze_sentiment(text)
        st.info(f"**Text:** {text}")
        st.success(f"**Result:** {sentiment} | Polarity: {polarity:.3f} | Subjectivity: {subjectivity:.3f}")

st.markdown("---")
st.caption("Made with ❤️ by Atharva Kadwe | "
           "BSc Computer Science @ BSBI Berlin | "
           "GitHub: github.com/atharva-kadwe")