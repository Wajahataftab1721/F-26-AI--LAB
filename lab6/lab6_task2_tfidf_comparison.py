
import runpy
import io
import contextlib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
with contextlib.redirect_stdout(io.StringIO()):
   data = runpy.run_path("lab6_task2_chunks.py")
   documents = data["documents"]
sentence_chunks = data["sentence_chunks"]
BUDGET = data["BUDGET"]
records = []
for doc_id, text in documents.items():
    chunks = sentence_chunks(doc_id, text, BUDGET)
    for chunk in chunks:
        records.append({
            "id": chunk["id"],
            "text": chunk["text"],
            "start": chunk["start"],
            "end": chunk["end"],
            "source": doc_id
        })
queries = [
    "How many days can a final-year student keep a project book with permission?",
    "Where should students store their practical work before leaving the computer lab?",
    "Can students submit a timetable correction after the deadline because of a portal error?"
]
chunk_texts = [record["text"] for record in records]
vectorizer = TfidfVectorizer(
    lowercase=True,
    stop_words="english",
    ngram_range=(1, 2)
)
chunk_vectors = vectorizer.fit_transform(chunk_texts)
query_vectors = vectorizer.transform(queries)
for query, query_vector in zip(queries, query_vectors):
    scores = cosine_similarity(query_vector, chunk_vectors)[0]
    print("\n" + "=" * 60)
    print("Query:", query)
    print("Matching evidence:")
    top_indices = scores.argsort()[::-1][:2]
    for index in top_indices:
        record = records[index]
        if scores[index] > 0:
            print("\nChunk ID:", record["id"])
            print("Source document:", record["source"])
            print("Similarity:", round(float(scores[index]), 3))
            print("Source offsets:", record["start"], "-", record["end"])
            print("Original evidence:", record["text"])
        else:
            print("\nNo matching evidence found.")

