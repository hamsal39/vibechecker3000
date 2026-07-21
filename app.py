import streamlit as st
from textblob import TextBlob
import requests
from bs4 import BeautifulSoup
import urllib.parse
from better_profanity import profanity
import nltk

nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)
nltk.download('averaged_perceptron_tagger', quiet=True)

from textblob import TextBlob
st.set_page_config(page_title="THE VIBE CHECKER 3000", layout="wide")


st.markdown(
        """
    <style>
    .stApp {
        background: linear-gradient(135deg, #ff007f 0%, #7b2cbf 50%, #00f5d4 100%);
        background-attachment: fixed;
    }
    h1, h2, h3, p, label {
        color: #ffffff !important;
        font-family: 'Comic Sans MS', sans-serif !important; 
    }
    .stTextInput input {
        color: #ffffff !important;
        background-color: rgba(255, 255, 255, 0.2) !important;
        border: 3px dashed #ffffff !important; 
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("🚀 THE ULTIMATE LIVE VIBE CHECKER 🚀")


with st.chat_message("assistant"):
    st.write("WASSUP! I am your epic AI assistant. Type literally anything below and I will go spy on Reddit to see if people think it's goated or trash!! 🔥")

st.write("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")


the_thing_they_searched = st.text_input("TYPE SOMETHING HERE OR ELSE:", placeholder="e.g., The Boys, Skibidi, Minecraft")


def go_get_reddit_posts(secret_word):
    link_maker = urllib.parse.quote(secret_word)
    reddit_url = f"https://www.reddit.com/search.rss?q={link_maker}&sort=relevance&t=all"
    
    fake_identity = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    try:
        internet_data = requests.get(reddit_url, headers=fake_identity, timeout=10)
    except requests.RequestException:
        st.error("Omg the internet broke coding is hard")
        return []

    if internet_data.status_code == 429:
        st.error("Bruh, Reddit is mad at us. Wait a sec and click enter again.")
        return []
        
    soup_mix = BeautifulSoup(internet_data.content, features="xml")
    all_the_titles = soup_mix.find_all("title")
    return [t.text for t in all_the_titles[1:16]]


if the_thing_they_searched:
    

    if profanity.contains_profanity(the_thing_they_searched):
        st.error("❌ CHILL OUT!!! This is inappropriate and unreasonable. ❌")
    else:
        with st.spinner("🚨 SCRAPING REDDIT RIGHT NOW HOLD ON TO YOUR SEATS..."):
            real_people_thoughts = go_get_reddit_posts(the_thing_they_searched)
            
        if not real_people_thoughts:
            st.warning("Nobody is talking about this lol. Search something else.")
        else:
            st.subheader(f"👇 HERE IS THE HONEST TRUTH ABOUT '{the_thing_they_searched}':")
            
            w_opinions = []    
            l_opinions = []   
            mid_opinions = []  
            
            for comment in real_people_thoughts:
                if not comment.strip():
                    continue
                    
                
                brain = TextBlob(comment)
                vibe_score = brain.sentiment.polarity
                
                if vibe_score > 0.05:
                    w_opinions.append(comment)
                elif vibe_score < -0.05:
                    l_opinions.append(comment)
                else:
                    mid_opinions.append(comment)
                    
            c1, c2, c3 = st.columns(3)
            
            with c1:
                st.markdown("### 😎 HUGE W (Positive)")
                st.metric("Total Ws", len(w_opinions))
                for t in w_opinions:
                    st.success(f"“{t}”")
                    
            with c2:
                st.markdown("### 😐 PURE MID (Neutral)")
                st.metric("Total Mids", len(mid_opinions))
                for t in mid_opinions:
                    st.info(f"“{t}”")
                    
            with c3:
                st.markdown("### 😡 MASSIVE L (Negative)")
                st.metric("Total Ls", len(l_opinions))
                for t in l_opinions:
                    st.error(f"“{t}”")
                    
            st.divider()
            if len(w_opinions) > len(l_opinions) and len(w_opinions) > len(mid_opinions):
                st.balloons() 
                st.success(f"👑 FINAL VERDICT: **{the_thing_they_searched}** IS ABSOLUTELY GOATED!!! CHILL VIBES ONLY!!!")
            elif len(l_opinions) > len(w_opinions) and len(l_opinions) > len(mid_opinions):
                st.error(f"💀 FINAL VERDICT: Everyone thinks **{the_thing_they_searched}** is total trash. Major L.")
            else:
                st.info(f"🤷‍♂️ FINAL VERDICT: Honestly it's just mid. People can't decide.")
