import os
import streamlit as st
from openai import OpenAI

# API key ophalen uit environment variabelen
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    st.error("❌ OPENAI_API_KEY niet gevonden. Zet eerst: export OPENAI_API_KEY='...'")
    st.stop()

# Client initialiseren
client = OpenAI(api_key=OPENAI_API_KEY)

st.set_page_config(page_title="Script.AI", page_icon="💻", layout="wide")

st.title("💻 Script.AI")
st.write("Genereer Linux scripts met AI")

# Invoer van de gebruiker
prompt = st.text_area("Wat wil je automatiseren?", placeholder="Bijv: maak een bash script dat alle logs in /var/log comprimeert")

if st.button("Genereer script"):
    if not prompt.strip():
        st.warning("⚠️ Geef eerst een beschrijving van je script")
    else:
        with st.spinner("AI is bezig..."):
            try:
                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {"role": "system", "content": "Je bent een AI die Linux Bash scripts schrijft en uitlegt."},
                        {"role": "user", "content": prompt}
                    ]
                )
                script = response.choices[0].message.content

                st.subheader("📜 Voorstel script")
                st.code(script, language="bash")

                st.download_button(
                    "⬇️ Download script",
                    data=script,
                    file_name="script.sh",
                    mime="text/x-shellscript"
                )
            except Exception as e:
                st.error(f"❌ Fout bij ophalen van script: {e}")

