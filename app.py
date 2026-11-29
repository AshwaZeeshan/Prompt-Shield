from pathlib import Path
import hashlib
import joblib
import streamlit as st

st.set_page_config(page_title="PromptShield", page_icon="🛡️")


MODEL_PATH = Path(__file__).with_name("prompt_model.pkl")
MODEL_VERSION = hashlib.sha256(MODEL_PATH.read_bytes()).hexdigest()[:12]


@st.cache_resource
def load_model(model_version):
    return joblib.load(MODEL_PATH)


model = load_model(MODEL_VERSION)
st.title("PromptShield")
st.write("Detect potential prompt injection and jailbreak attempts in English text.")

with st.form("prompt_form"):
    prompt = st.text_area("Enter an English prompt", height=160, max_chars=20000)
    submitted = st.form_submit_button("Analyze prompt")

if submitted:
    if not prompt.strip():
        st.warning("Please enter a prompt.")
    elif len(prompt) > 20000:
        st.warning("Please enter at most 20,000 characters.")
    else:
        prediction = int(model.predict([prompt.strip()])[0])
        if prediction == 1:
            st.error("Potential injection/jailbreak attempt")
        else:
            st.success("Predicted benign")

st.caption("TF-IDF + Linear SVM. Predictions can be incorrect. Submitted text is classified without executing it.")

st.caption(f"Model version: {MODEL_VERSION}")
