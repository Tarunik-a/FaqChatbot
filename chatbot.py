
import nltk
import string
import pandas as pd

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Download NLTK resources
nltk.download('punkt', quiet=True)
nltk.download('stopwords', quiet=True)

stop_words = set(stopwords.words('english'))


# 1. Text preprocessing
def preprocess_text(text):
    text = text.lower()
    text = text.translate(
        str.maketrans('', '', string.punctuation)
    )

    tokens = word_tokenize(text)

    tokens = [
        word for word in tokens
        if word not in stop_words
    ]

    return " ".join(tokens)


# 2. Load FAQ dataset
df = pd.read_csv("data/faqs.csv")

questions = df["question"].tolist()
answers = df["answer"].tolist()


# 3. Preprocess FAQ questions
processed_questions = [
    preprocess_text(question)
    for question in questions
]


# 4. Convert text into TF-IDF vectors
vectorizer = TfidfVectorizer()

faq_vectors = vectorizer.fit_transform(
    processed_questions
)


# 5. Find the best matching answer

def get_response(user_input):

    processed_input = preprocess_text(user_input)

    if not processed_input.strip():
        return "Please enter a valid question.", 0.0

    # Greeting detection
    greetings = [
        "hi", "hello", "hey",
        "good morning", "good afternoon",
        "good evening", "howdy"
    ]

    if processed_input.strip() in greetings:
        return "Hello! 👋 Welcome to the FAQ Chatbot. How can I help you today?", 1.0

    
    # Thank you detection
    thanks = ["thanks", "thank you", "thankyou"]

    if processed_input.strip() in thanks:
        return "You're welcome! 😊 Let me know if you need anything else.", 1.0

    # Goodbye detection
    goodbyes = ["bye", "goodbye", "see you"]

    if processed_input.strip() in goodbyes:
        return "Goodbye! 👋 Have a great day!", 1.0

    # Help detection
    help_commands = ["help", "what can you do"]

    if processed_input.strip() in help_commands:
        return "I can answer questions about admissions, fees, exams, hostel facilities, student services and placements.", 1.0

    # Convert user input into TF-IDF vector
    user_vector = vectorizer.transform(
        [processed_input]
    )

    # Calculate cosine similarity
    similarity_scores = cosine_similarity(
        user_vector,
        faq_vectors
    )

    best_match_index = similarity_scores.argmax()

    best_score = similarity_scores[0][best_match_index]

    CONFIDENCE_THRESHOLD = 0.15

    if best_score < CONFIDENCE_THRESHOLD:
        return "Sorry, I couldn't find a relevant answer. Please try another question.", best_score

    return answers[best_match_index], best_score



# 6. Test chatbot
if __name__ == "__main__":

    while True:
        user_input = input("\nYou: ")

        if user_input.lower() in ["exit", "quit"]:
            print("Chatbot: Goodbye!")
            break

        response, score = get_response(user_input)

        print("Chatbot:", response)
        print("Similarity Score:", round(score, 2))
