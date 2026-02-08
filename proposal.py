import streamlit as st

# --- INITIAL SETUP ---
st.set_page_config(page_title="For My Forever", page_icon="❤️", layout="wide")

# --- DATA: YOUR IMAGES ---
hero_photos = [
    "https://i.imgur.com/zwWvQfI.jpeg",
    "https://i.imgur.com/FZh42Ki.jpeg",
    "https://i.imgur.com/zEL0gqF.jpeg"
]

moments = [
    {"url": "https://i.imgur.com/NKqOf9t.jpeg", "title": "The Beginning",
     "text": "I remember the first time I saw you..."},
    {"url": "https://i.imgur.com/vCMOiYW.jpeg", "title": "Our First Date",
     "text": "I was so nervous, but you made it easy..."},
    {"url": "https://i.imgur.com/oJLxalM.jpeg", "title": "My Favorite Memory",
     "text": "Nothing beats the way you laugh at my jokes."}
]

# --- CUSTOM CSS ---
st.markdown("""
    <style>
    .stApp {
        background-color: #fff0f3;
        background-image: url("https://www.transparenttextures.com/patterns/hearts.png");
    }

    .string-container {
        border-top: 3px solid #590d22;
        margin-top: 50px;
        margin-bottom: 20px;
        display: flex;
        justify-content: space-around;
    }

    .polaroid {
        background: white;
        padding: 10px 10px 30px 10px;
        border-radius: 5px;
        box-shadow: 0 4px 10px rgba(0,0,0,0.2);
        width: 180px;
        text-align: center;
        position: relative;
        display: inline-block;
    }

    .polaroid::before {
        content: "";
        position: absolute;
        top: -15px;
        left: 45%;
        width: 12px;
        height: 30px;
        background: #d4a373;
        border-radius: 2px;
        z-index: 10;
    }

    .tilt-left { transform: rotate(-5deg); }
    .tilt-right { transform: rotate(5deg); }

    h1, h2, h3 { color: #ff4d6d !important; font-family: 'Georgia', serif; text-align: center; }

    .stButton > button {
        display: block;
        margin: 0 auto;
        background-color: #ff4d6d;
        color: white;
        border-radius: 50px;
        padding: 15px 40px;
        font-weight: bold;
        border: none;
    }
    </style>
    """, unsafe_allow_html=True)

# --- NAVIGATION ---
if 'page' not in st.session_state:
    st.session_state.page = "home"

# --- PAGE 1: HOME ---
if st.session_state.page == "home":
    st.markdown("<br>", unsafe_allow_html=True)
    cols = st.columns(len(hero_photos))
    for i, (col, img_url) in enumerate(zip(cols, hero_photos)):
        tilt_class = "tilt-left" if i % 2 == 0 else "tilt-right"
        col.markdown(f"""
            <div class="string-container">
                <div class="polaroid {tilt_class}">
                    <img src="{img_url}" style="width: 100%; height: 160px; object-fit: cover;">
                </div>
            </div>
        """, unsafe_allow_html=True)

    st.title("Hi My Love ❤️")
    st.write("<p style='text-align:center;'>Welcome to our special place. I hope you enjoy the journey...</p>", unsafe_allow_html=True)

    if st.button("Enter Our Story ✨"):
        st.session_state.page = "moments"
        st.rerun()

# --- PAGE 2: MOMENTS ---
elif st.session_state.page == "moments":
    st.title("⭐ Our Beautiful Moments")
    for m in moments:
        col1, col2 = st.columns([1, 1], gap="large")
        with col1:
            st.image(m["url"], use_container_width=True)
        with col2:
            st.write(f"### {m['title']}")
            st.write(f"<p style='text-align:left;'>{m['text']}</p>", unsafe_allow_html=True)
        st.markdown("---")
    if st.button("I have one more thing to say... ➡"):
        st.session_state.page = "proposal"
        st.rerun()

# --- PAGE 3: THE PROPOSAL ---
elif st.session_state.page == "proposal":
    st.title("Will you be my Valentine?")
    if st.button("YES! ❤️", use_container_width=True):
        st.session_state.page = "success"
        st.rerun()

    st.markdown("""
        <div style="height: 300px; display: flex; justify-content: center; align-items: center; position: relative;">
            <button id="no-button" 
                style="position: absolute; background-color: #ffb3c1; color: white; border-radius: 20px; padding: 10px 25px; border: none; cursor: pointer; transition: 0.1s; z-index: 1000;"
                onmouseover="moveBtn(this)">
                No
            </button>
        </div>
        <script>
        function moveBtn(obj) {
            var x = Math.floor(Math.random() * 80) + 5;
            var y = Math.floor(Math.random() * 80) + 5;
            obj.style.left = x + "%";
            obj.style.top = y + "%";
        }
        </script>
    """, unsafe_allow_html=True)

# --- PAGE 4: SUCCESS ---
elif st.session_state.page == "success":
    st.balloons()
    st.title("YAY! I LOVE YOU! 💖")
    st.image("https://i.imgur.com/revqKkH.jpeg", use_container_width=True)