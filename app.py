import streamlit as st
import pandas as pd
from sentence_transformers import SentenceTransformer, util


model = SentenceTransformer('all-MiniLM-L6-v2')

st.title("GenAI Question Manager")


uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file:
    if "dataset" not in st.session_state:
        st.session_state["dataset"] = pd.read_csv(uploaded_file)

    st.subheader("📊 Current Dataset Preview")
    st.dataframe(st.session_state["dataset"])

   
    use_case = st.selectbox("Choose a use case", ["Add Question", "Find Duplicate Questions"])

    if use_case == "Add Question":
        new_q = st.text_input("Enter a new question:")

        if st.button("Add Question"):
            if new_q.strip() == "":
                st.warning("Please enter a valid question.")
            else:
                dataset = st.session_state["dataset"]

                
                existing_embeddings = model.encode(dataset["Question"].tolist(), convert_to_tensor=True)
                new_embedding = model.encode(new_q, convert_to_tensor=True)

                
                cos_scores = util.pytorch_cos_sim(new_embedding, existing_embeddings)[0]
                top_result = cos_scores.argmax().item()
                similarity = cos_scores[top_result].item()

                if similarity > 0.75:  
                    st.error(f"❌ Similar question already exists:\n\n**{dataset['Question'][top_result]}**\n(Similarity: {similarity:.2f})")
                else:
                    st.session_state["dataset"] = pd.concat(
                        [dataset, pd.DataFrame([{"Question": new_q}])],
                        ignore_index=True
                    )
                    st.success("✅ Question added successfully!")

                 
                st.subheader("📌 Updated Dataset")
                st.dataframe(st.session_state["dataset"])

    elif use_case == "Find Duplicate Questions":
        dataset = st.session_state["dataset"]
        st.subheader("🔍 Checking for Duplicate Questions...")

        duplicates = []
        embeddings = model.encode(dataset["Question"].tolist(), convert_to_tensor=True)

        for i in range(len(dataset)):
            for j in range(i + 1, len(dataset)):
                sim = util.pytorch_cos_sim(embeddings[i], embeddings[j]).item()
                if sim > 0.75:
                    duplicates.append({"Q1": dataset["Question"][i], "Q2": dataset["Question"][j], "Similarity": round(sim, 2)})

        if duplicates:
            dup_df = pd.DataFrame(duplicates)
            st.subheader("⚠️ Duplicate Questions Found")
            st.table(dup_df)
        else:
            st.info("🎉 No duplicates found in the dataset.")
