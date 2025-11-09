import spacy
import streamlit as st
import json
# Load spaCy model
print("Loading model...")
nlp = spacy.load("en_core_web_sm")

# Streamlit page setup
st.title("💰 Financial Information Extractor")
st.write("Extract named entities (like companies, money amounts, dates, etc.) from text using SpaCy NLP.")

# Text input
text = st.text_area("Enter financial text here:", height=200, value="Apple reported a quarterly revenue of $90 billion in 2023.")

if st.button("🔍 Extract Entities"):
    if text.strip():
        # Process text
        doc = nlp(text)

        entities = []
        for ent in doc.ents:
            entities.append({"text": ent.text, "label": ent.label_})

        # Display results
        st.subheader("Extracted Named Entities")
        if entities:
            for e in entities:
                st.write(f"**{e['text']}** → _{e['label']}_")
        else:
            st.warning("No named entities found.")

        # Option to download as JSON
        json_data = json.dumps(entities, indent=4)
        st.download_button("💾 Download as JSON", json_data, "entities.json", "application/json")
    else:
        st.error("Please enter some text first.")
