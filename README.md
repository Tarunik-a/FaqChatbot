# FaqChatbot
# 🤖 AI FAQ Chatbot using NLP

An AI-powered Frequently Asked Questions (FAQ) chatbot built using Python and Natural Language Processing (NLP). It understands user questions, identifies the most relevant FAQ using TF-IDF and Cosine Similarity, and provides appropriate responses through an interactive Streamlit web interface.

## 🚀 Features

- **NLP Text Preprocessing:** Cleans user input using NLTK.
- **TF-IDF Vectorization:** Converts FAQ questions into numerical representations.
- **Cosine Similarity:** Finds the most relevant FAQ based on question similarity.
- **Greeting Detection:** Responds to greetings such as Hi, Hello and Hey.
- **Conversational Responses:** Handles thanks, goodbye and help commands.
- **Fallback Handling:** Responds appropriately when no relevant FAQ is found.
- **Interactive Interface:** Provides a chatbot interface using Streamlit.
- **Chat History:** Maintains conversation history during the session.
- **Clear Chat:** Allows users to reset the conversation.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| NLTK | Text preprocessing |
| Scikit-learn | TF-IDF and Cosine Similarity |
| Pandas | FAQ dataset handling |
| Streamlit | Web interface |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
FAQ_Chatbot/
│
├── data/
│   └── faqs.csv
│
├── app.py
├── chatbot.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Tarunik-a/FaqChatbot.git
```

### 2. Navigate to the project directory

```bash
cd FaqChatbot
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Download NLTK resources

```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"
```

### 7. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🧠 How It Works

1. The user enters a question through the Streamlit interface.
2. NLTK preprocesses the input by converting it to lowercase, removing punctuation and eliminating stopwords.
3. FAQ questions are converted into TF-IDF vectors.
4. Cosine Similarity compares the user's question against the FAQ dataset.
5. The chatbot identifies the closest matching question.
6. The corresponding answer is displayed to the user.
7. If the similarity score is below the configured threshold, a fallback response is returned.

## 📊 Sample Questions

| User Question | Expected Response |
|---|---|
| How can I reset my password? | Student portal password instructions |
| When will exam results be announced? | Examination results information |
| Is hostel accommodation available? | Hostel accommodation information |
| How can I apply for an internship? | Internship application information |
| Hi | Greeting response |

## 🔮 Future Enhancements

- Expand the FAQ dataset with more real-world questions.
- Add semantic search using sentence embeddings.
- Integrate a database for dynamic FAQ management.
- Support multiple languages.
- Add an administrator dashboard.
- Deploy the chatbot online.

## 👩‍💻 Author

**Tarunika A**

GitHub: [Tarunik-a](https://github.com/Tarunik-a)

---

⭐ If you find this project useful, consider giving the repository a star!
