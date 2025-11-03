import streamlit as st

# --- PAGE SETUP ---
about_page = st.Page("views/overview.py", title="Overview", icon="🏠")
profile_page = st.Page("views/profile.py", title="Profile", icon="👤")
analytics_page = st.Page("views/analytics.py", title="Analytics", icon="📊")
prediction_page = st.Page("views/predictions.py", title="Predictions", icon="🔮")
chatbot_page = st.Page("views/chatbot.py", title="Chatbot", icon="🤖")

# --- NAVIGATION SETUP ---
st.sidebar.title("Navigasi")
page = st.sidebar.radio("Pilih Halaman", ["Overview", "Profile", "Analytics", "Predictions", "Chatbot"])

if page == "Overview":
    import views.overview
elif page == "Profile":
    import views.profile
elif page == "Analytics":
    import views.analytics
elif page == "Predictions":
    import views.predictions
elif page == "Chatbot":
    import views.chatbot
