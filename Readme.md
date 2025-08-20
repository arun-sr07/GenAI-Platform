
# 🧠 GenAI Question Deduplication System

A **Streamlit-based application** that helps prevent duplicate or near-duplicate questions in a question bank.  
Built using **Sentence Transformers (all-MiniLM-L6-v2)** for semantic similarity detection.  

---

## 🚀 Features
- 📂 **Upload Dataset (CSV)**  
  Upload your question dataset and preview it instantly.  

- ➕ **Add New Question with Duplicate Check**  
  - If a **similar/duplicate question** already exists → shows existing match + similarity score.  
  - If unique → adds it to the dataset and updates preview.  

- 🔍 **Find Duplicates in Dataset**  
  Automatically scans dataset for semantically similar questions and lists duplicates with similarity scores.  

- 🖼 **Interactive UI with Streamlit**  
  Clean and simple workflow to manage question banks.  

---

## 🛠 Tech Stack
- [Python 3.9+](https://www.python.org/)  
- [Streamlit](https://streamlit.io/) – interactive web app  
- [Pandas](https://pandas.pydata.org/) – dataset handling  
- [Sentence Transformers](https://www.sbert.net/) – semantic embeddings  
- [scikit-learn](https://scikit-learn.org/) – cosine similarity  

---

## ⚙️ Installation

Clone the repo:
```bash
git clone https://github.com/your-username/genai-question-deduplication.git
cd genai-question-deduplication
````

Create & activate a virtual environment:

```bash
python -m venv venv
source venv/bin/activate   # On Mac/Linux
venv\Scripts\activate      # On Windows
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

Run the Streamlit app:

```bash
streamlit run app.py
```

Steps:

1. Upload a CSV file with a `question` column.
2. Preview the dataset.
3. Use **Add Question** → checks for duplicates before adding.
4. Use **Find Duplicates** → scans entire dataset for similar questions.

---

## 📊 Example Workflow

1. Upload `questions.csv`
2. Try adding: *"What is Python used for?"*

   * If a similar one exists →
     `Found duplicate: "Explain the use cases of Python" (Similarity: 0.88)`
   * Else → added successfully.
3. Run **Find Duplicates** → See all matches within dataset.

---

## ✅ Benefits

* Prevents **duplicate question creation**.
* Ensures **high-quality, clean question banks**.
* Saves **time** for content creators & evaluators.

---

## 📌 Future Improvements

* Support for **multi-language questions**.
* Integration with **databases (MongoDB, PostgreSQL)** instead of CSV.
* API endpoint for duplicate check.

---

## 👨‍💻 Author

Developed by **Arun Srinivasan** ✨


```
