from sentence_transformers import SentenceTransformer
import numpy as np

faqs = [
    {
        "id": "faq:password",
        "question": "How do I reset my password?",
        "answer": "Use the recovery link on the login page.",
        "source": "it_help.txt"
    },
    {
        "id": "faq:submit",
        "question": "Where do I submit my assignment?",
        "answer": "Use the assignment upload page in the learning portal.",
        "source": "assessment.txt"
    },
    {
        "id": "faq:late",
        "question": "Can illness justify a late submission?",
        "answer": "Request an extension with medical evidence before the deadline.",
        "source": "handbook.txt"
    }
]

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2",
    device="cpu"
)

questions = [record["question"] + " " + record["answer"] for record in faqs]

embeddings = model.encode(questions, normalize_embeddings=True)

query = "How can I upload my coursework?"
query_embedding = model.encode([query], normalize_embeddings=True)

scores = (query_embedding @ embeddings.T)[0]

print("User Query:", query)
print("\nSuggested Questions:")

for i in np.argsort(-scores):
    print("\nID:", faqs[i]["id"])
    print("Question:", faqs[i]["question"])
    print("Similarity:", round(float(scores[i]), 3))
    print("Answer:", faqs[i]["answer"])
    print("Source:", faqs[i]["source"])