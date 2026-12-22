import streamlit as st
import joblib

model = joblib.load('divorce_prediction_model.pkl')
st.title("Relationship Guide")
st.write("Apne relationship ke bare mein likho, model guide kare ga")

text = st.text_area("Yahan likho, jese: humari roz larai hoti hai, wo meri baat nahi sunta")

st.write("Ya in sawalo ke jawab do:")
def yesno(q):
    return 4 if st.radio(q, ["No", "Yes"], horizontal=True) == "Yes" else 0

q1 = yesno("1. Kya ap dono mein larai hoti hai?")
q2 = yesno("2. Kya ap ek dusre ko samajhte nahi ho?")
q3 = yesno("3. Kya ap alag hone ka sochte ho?")
q4 = yesno("4. Kya ap ek dusre pe chillate ho?")
q5 = yesno("5. Kya ap sath khush nahi ho?")
q6 = yesno("6. Kya baat cheet band ho gayi hai?")

if st.button("Guide Karo"):
    score = [q1,q2,q3,q4,q5,q6]
    # Text se words pakro
    bad_words = ["larai","gussa","chillata","chillati","alag","divorce","khush nahi","baat nahi","ignore","dhoka","nafrat"]
    text_score = sum(1 for w in bad_words if w in text.lower())
    if text_score >= 3:
        score = [4,4,4,4,4,4]
    elif text_score >= 1:
        score = [max(s,2) for s in score]
    
    avg = round(sum(score)/6)
    answers = [avg]*54
    answers[:6] = score
    result = model.predict([answers])
    
    if result[0] == 1:
        st.error("Model ke hisab se relationship khatre mein hai")
        st.write("Guide: Larai ke waqt baat roko, thande dimag se suno, ek dusre ko time do, masla bar bar ho raha hai to kisi bare ya counselor se baat karo.")
    else:
        st.success("Model ke hisab se relationship theek hai")
        st.write("Guide: Aise hi baat cheet jari rakho, ek dusre ki respect karo aur time do.")
