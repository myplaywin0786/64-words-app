
import streamlit as st
import random
from pathlib import Path

st.set_page_config(page_title="64 शब्द जेनरेटर", layout="centered")

st.title("🔢 64 अल्फ़ान्यूमेरिक शब्द (Web App)")
st.write("यह ऐप हर बार 64 शब्द (words) जनरेट करता है — आप शब्द की लंबाई चुन सकते हैं और अपनी अपलोड की हुई फाइल से कैरेक्टर भी उपयोग कर सकते हैं।")

# Option: use uploaded file or default character set
st.sidebar.header("सेटिंग्स")
use_uploaded = st.sidebar.checkbox("अपलोड की हुई फ़ाइल से कैरेक्टर्स इस्तेमाल करें (alphanumeric.docx)", value=True)
word_length = st.sidebar.number_input("हर शब्द की लंबाई (characters)", min_value=1, max_value=32, value=6, step=1)
num_words = st.sidebar.number_input("कुल शब्द (words)", min_value=1, max_value=256, value=64, step=1)

# Try reading uploaded file (if present on server path)
default_chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
characters = default_chars

# If the user uploaded/placed a file named alphanumeric.docx in the same folder, try to read simple text from it.
known_path = Path('/mnt/data/alphanumeric.docx')
if use_uploaded and known_path.exists():
    try:
        # Try to extract plain text using python-docx (if available)
        from docx import Document
        doc = Document(known_path)
        txt = " ".join(p.text for p in doc.paragraphs)
        # collect unique characters that are letters or digits
        chars = []
        for ch in txt:
            if ch.isalnum() and ch not in chars:
                chars.append(ch)
        if chars:
            characters = "".join(chars)
    except Exception as e:
        # fallback: keep default set
        st.sidebar.write("फ़ाइल पढ़ने में समस्या: 'python-docx' उपलब्ध नहीं या फ़ाइल फॉर्मैट अप्रत्याशित है। डिफ़ॉल्ट अाक्षर इस्तेमाल होंगे।")
elif use_uploaded:
    st.sidebar.write("फ़ाइल `/mnt/data/alphanumeric.docx` सर्वर पर नहीं मिली — डिफ़ॉल्ट सेट प्रयोग किया जा रहा है।")

st.sidebar.markdown(f"**इस्तेमाल होने वाले कैरेक्टर्स:** `{characters}`")

def generate_words(num_words=64, word_length=6, characters=characters):
    words = []
    for _ in range(num_words):
        word = ''.join(random.choice(characters) for _ in range(word_length))
        words.append(word)
    return words

if st.button("नए शब्द बनाइए"):
    words = generate_words(num_words=int(num_words), word_length=int(word_length))
    formatted = " ".join(words)
    st.text_area("Generated Words (एक लाइन में):", formatted, height=180)

    st.write("### ग्रिड व्यू")
    cols = st.columns(8)
    for i, word in enumerate(words):
        with cols[i % 8]:
            st.write(word)

st.write("---")
st.write("खुली सलाह: यदि आप चाहते हैं कि हर 'शब्द' सिर्फ़ एक कैरेक्टर हो, तो शब्द की लंबाई को 1 सेट कर दें।")
st.write("अगर आप अपनी खुद की सूची (विशेष शब्द/अक्षर) उपयोग करना चाहते हैं तो `/mnt/data/alphanumeric.docx` फाइल अपडेट करके फिर से चलाएँ।")
