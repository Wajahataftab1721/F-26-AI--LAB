
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
faqs = [
    ("How can I reset my password?",
     "Click on Forgot Password on the login page to reset your password.",
     "University IT Helpdesk Guide"),
    ("How can I check my attendance?",
     "You can check your attendance by logging into the student portal.",
     "Student Portal User Guide"),
]
questions = [faq[0] for faq in faqs]
vectorizer = TfidfVectorizer(stop_words="english")
question_vectors = vectorizer.fit_transform(questions)
print("===Welcome to Helpdesk Chatbot!===")
print("Type exit to stop.")
while True:
    user_question = input("\nYou: ").strip()
    if user_question.lower() == "exit":
        print("Chatbot: Goodbye!")
        break
    if user_question == "":
        print("Chatbot: Please enter a question.")
        continue
    found = False
    for faq in faqs:
        if user_question.lower().strip("?.! ") == faq[0].lower().strip("?.! "):
            print("Chatbot:", faq[1])
            print("Source:", faq[2])
            found = True
            break
    if found:
        continue
    user_vector = vectorizer.transform([user_question])
    scores = cosine_similarity(user_vector, question_vectors)
    best_index = scores.argmax()
    best_score = scores[0][best_index]
    if best_score > 0.40:
        print("Chatbot: I found a similar question.")
        print("Did you mean:", questions[best_index])
        reply = input("Please confirm (yes/no): ")
        if reply.lower() == "yes":
            print("Chatbot:", faqs[best_index][1])
            print("Source:", faqs[best_index][2])
        else:
            print("Chatbot: Please try another question.")
    else:
        print("Chatbot: Sorry, I don't have an answer for this question.")
