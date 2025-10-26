import streamlit as st
from modules.lexer import tokenize
from modules.parser import analyze
from modules.generator import generate_pseudocode

st.set_page_config(page_title="Natural Language → Pseudocode", layout="centered")

st.markdown("<h1 style='text-align:center;color:#4b6cb7;'>🧠 Natural Language → Pseudocode Converter</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;color:#555;'>Enter a programming instruction in English and get pseudocode instantly.</p>", unsafe_allow_html=True)

sentence = st.text_input("💬 Enter instruction:", placeholder="e.g., Find the largest number in the list")

if st.button("🔍 Generate Pseudocode"):
    if sentence.strip() == "":
        st.warning("Please enter a valid instruction.")
    else:
        tokens = tokenize(sentence)
        intent = analyze(tokens)
        pseudocode = generate_pseudocode(intent)

        st.markdown("### 🧩 Tokens")
        st.code(str(tokens))

        st.markdown("### 🧠 Detected Intent")
        st.info(intent)

        st.markdown("### 🧾 Generated Pseudocode")
        st.code(pseudocode)

        st.success("✅ Conversion successful!")
