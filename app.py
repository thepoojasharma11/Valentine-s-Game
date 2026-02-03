import streamlit as st
import time

st.set_page_config(page_title="Valentine Challenge puntey Sagarey💘", page_icon="💝")

st.title("💘 Valentine Challenge 💘")
st.write("Only one correct path… choose wisely 😌")

if "step" not in st.session_state:
    st.session_state.step = 1

# ---------------- STEP 1 ----------------
if st.session_state.step == 1:
    st.subheader("🎁 Question 1")
    st.write("To unlock my heart ❤️, you must buy me ALL of these:")

    st.markdown("""
    👢 **Boots**  
    🇮🇩 **Trip to Indonesia**  
    🍫 **Chocolates**  
    👜 **Cute Bag**  
    🎁 **Surprise Gift**
    """)

    if st.button("YES 😍 I agree"):
        st.session_state.step = 2
        st.rerun()

    if st.button("NO 😬"):
        st.error("❌ Wrong choice. Love requires sacrifice 😂")

# ---------------- STEP 2 ----------------
elif st.session_state.step == 2:
    st.subheader("💖 Question 2")
    answer = st.text_input("Who is the most beautiful person in the world?")

    if st.button("Submit"):
        if "pooja" in answer.lower() or "you" in answer.lower():
            st.success("😌 Correct. Smart boyfriend!")
            st.session_state.step = 3
            time.sleep(1)
            st.rerun()
        else:
            st.error("❌ Incorrect. Think again 😤")

# ---------------- STEP 3 ----------------
elif st.session_state.step == 3:
    st.subheader("🍽️ Question 3")
    choice = st.radio(
        "Choose our ideal date:",
        [
            "Netflix and chill 📺",
            "Long drive with music 🎶🚗",
            "Candle light dinner 🌹🍝",
            "ALL OF THE ABOVE 😍"
        ]
    )

    if st.button("Lock this answer"):
        if "ALL" in choice:
            st.success("🥰 Perfect choice!")
            st.session_state.step = 4
            time.sleep(1)
            st.rerun()
        else:
            st.warning("Hmm… acceptable, but there was a better answer 😉")

# ---------------- STEP 4 ----------------
elif st.session_state.step == 4:
    st.subheader("🔮 Question 4")
    future = st.text_area("Where do you see us in the future? 💭")

    if st.button("Next ❤️"):
        if future.strip() != "":
            st.success("Aww 🥺❤️")
            st.session_state.step = 5
            time.sleep(1)
            st.rerun()
        else:
            st.error("Don't be shy 😌 write something!")

# ---------------- FINAL ----------------
elif st.session_state.step == 5:
    st.subheader("💌 FINAL QUESTION")
    st.write("After passing all rounds…")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("YES 💖"):
            st.balloons()
            st.success("🎉 YAYYYYY 🎉")
            st.markdown("## 💘 You are officially my Valentine 💘")
            st.markdown("🇮🇩 *Indonesia trip loading…* 😌✈️")

    with col2:
        if st.button("NO 💔"):
            st.error("❌ Wrong answer detected 😤 Try again!")
