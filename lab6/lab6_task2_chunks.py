
import re
documents = {
    "DOC1": """The university library provides study spaces and learning resources for all registered students. Students must show their university cards when entering the building. The library opens at eight in the morning and closes at six in the evening from Monday to Friday. On Saturdays, it closes at two in the afternoon. Students can borrow up to three books for fourteen days. Rule: Every borrowed book must be returned within fourteen days. Exception: Final-year students may keep one project reference book for twenty-one days if the librarian gives written approval. Students should check their university email for reminders about due dates. A late return may result in a fine based on the current library policy. If a book is lost, the student must inform the library staff and follow the replacement procedure. Quiet study rooms are available on the second floor, while group rooms must be booked through the student portal. Food is not allowed near books or computers, but water in a closed bottle is permitted. During examination weeks, opening hours may change, and the updated schedule is displayed near the entrance. Students should keep their desks clean and return chairs before leaving. The library staff can help students find books, use the catalogue, and access online journals. One student may not use another student's card to borrow books. All users are expected to respect the study environment and follow staff instructions.""",

    "DOC2": """The computer laboratory is used for programming classes, practical tests, and individual practice. Students should arrive on time and sit at their assigned workstations. Bags must be kept in the storage area so that walkways remain clear. Rule: Students must save their practical work in the assigned course folder before leaving the laboratory. Exception: A student using a temporary guest computer may save the work on a USB drive if the instructor has approved it. Students should not install software or change system settings without permission. Any computer problem must be reported to the lab assistant. Food and drinks are not allowed near the equipment. Students must use their own login details and should sign out after finishing. The instructor explains the task before the practical session begins. Some assignments require students to work in pairs, but each student must submit their own report. The laboratory has printers, scanners, headphones, and shared devices that should be returned after use. If a computer stops responding, students should wait for help instead of repeatedly pressing keys. At the end of the session, students must close their files, log out, and leave the desk clean. The lab assistant checks the room after each class. Students are responsible for protecting their saved work and keeping their passwords private.""",

    "DOC3": """The student support office helps learners with academic questions, timetable issues, and campus services. Students can visit the office during normal working hours or send a message through the university portal. Rule: A student must submit a timetable correction request within five working days after the timetable is published. Exception: A request submitted later may still be reviewed when the student provides evidence of a portal error or an approved course change. Students should include their name, registration number, course title, and a clear explanation in every request. The office usually replies within three working days. During busy registration periods, replies may take longer because many requests are received at the same time, staff members must check each student's record carefully, verify the submitted information, and make sure that every requested change follows the university's official academic policies before giving a final answer. This review helps prevent incorrect changes and ensures that every student receives information that matches the official academic record. Students should not send the same request many times because duplicate messages can slow down the process. Urgent problems should be discussed with the course coordinator. The support office cannot change examination marks, but it can guide students to the correct department. Notices about office closures are posted on the university website. Students should keep the reference number given after submitting an online request. If no reply arrives after the stated period, the student may contact the office again and provide that reference number."""
}
labels = {
    "DOC1": [
        "Rule: Every borrowed book must be returned within fourteen days.",
        "Exception: Final-year students may keep one project reference book for twenty-one days if the librarian gives written approval."
    ],

    "DOC2": [
        "Rule: Students must save their practical work in the assigned course folder before leaving the laboratory.",
        "Exception: A student using a temporary guest computer may save the work on a USB drive if the instructor has approved it."
    ],

    "DOC3": [
        "Rule: A student must submit a timetable correction request within five working days after the timetable is published.",
        "Exception: A request submitted later may still be reviewed when the student provides evidence of a portal error or an approved course change."
    ]
}
BUDGET = 40
def get_words(text):
    return list(re.finditer(r"\b\w+(?:['\u2019]\w+)*\b", text))
def make_chunk(doc_id, method, number, text, start, end):
    return {
        "id": doc_id + "_" + method + "_" + str(number),
        "start": start,
        "end": end,
        "text": text[start:end]
    }
def fixed_chunks(doc_id, text, budget, overlap):
    if budget <= 0:
        raise ValueError("Budget must be greater than zero.")
    if overlap < 0 or overlap >= budget:
        raise ValueError("Overlap must be between 0 and budget - 1.")
    words = get_words(text)
    chunks = []
    start = 0
    while start < len(words):
        end = min(start + budget, len(words))
        chunk = make_chunk(
            doc_id,
            "Fixed" + str(overlap),
            len(chunks) + 1,
            text,
            words[start].start(),
            words[end - 1].end()
        )
        chunks.append(chunk)
        if end == len(words):
            break
        start = end - overlap
    return chunks
def split_sentences(text):
    sentences = []
    pattern = r".+?(?:[.!?](?=\s|$)|$)"
    for match in re.finditer(pattern, text, re.S):
        start = match.start()
        end = match.end()
        while start < end and text[start].isspace():
            start += 1
        while end > start and text[end - 1].isspace():
            end -= 1
        if start < end:
            sentences.append((start, end))
    return sentences
def sentence_chunks(doc_id, text, budget):
    chunks = []
    current_start = None
    current_end = None
    current_count = 0
    def save_chunk():
        if current_start is not None:
            chunks.append(make_chunk(
                doc_id,
                "Sentence",
                len(chunks) + 1,
                text,
                current_start,
                current_end
            ))
    for sent_start, sent_end in split_sentences(text):
        sentence_words = get_words(text[sent_start:sent_end])
        count = len(sentence_words)
        if count > budget:
            save_chunk()
            current_start = None
            current_end = None
            current_count = 0
            for i in range(0, count, budget):
                part = sentence_words[i:i + budget]
                start = sent_start + part[0].start()
                end = sent_start + part[-1].end()
                chunks.append(make_chunk(
                    doc_id,
                    "Sentence",
                    len(chunks) + 1,
                    text,
                    start,
                    end
                ))
        elif current_count + count <= budget:
            if current_start is None:
                current_start = sent_start
            current_end = sent_end
            current_count += count
        else:
            save_chunk()
            current_start = sent_start
            current_end = sent_end
            current_count = count
    save_chunk()
    return chunks
def compare_chunks(doc_id, text, chunks, method):
    original_count = len(get_words(text))
    sizes = [len(get_words(chunk["text"])) for chunk in chunks]
    total_words = sum(sizes)
    repeated_words = total_words - original_count
    print("\nMethod:", method)
    print("Document:", doc_id)
    print("Original word count:", original_count)
    print("Number of chunks:", len(chunks))
    print("Chunk sizes:", sizes)
    print("Total words in chunks:", total_words)
    print("Repeated words:", max(0, repeated_words))
    for chunk in chunks:
        print("\nChunk ID:", chunk["id"])
        print("Source offsets:", chunk["start"], "-", chunk["end"])
        print("Word count:", len(get_words(chunk["text"])))
        print("Text:", chunk["text"])
    for label in labels[doc_id]:
        found = any(label in chunk["text"] for chunk in chunks)
        print(
            label.split(":")[0],
            "survives completely in one chunk:",
            found
        )
for doc_id, text in documents.items():
    print("\n" + "=" * 50)
    print("DOCUMENT:", doc_id)
    word_count = len(get_words(text))
    print("Document word count:", word_count)
    if not 150 <= word_count <= 250:
        print("Warning: Document word count is outside the required range.")
    chunks0 = fixed_chunks(doc_id, text, BUDGET, 0)
    chunks10 = fixed_chunks(doc_id, text, BUDGET, 10)
    chunks_sentence = sentence_chunks(doc_id, text, BUDGET)
    compare_chunks(doc_id, text, chunks0, "Overlap 0")
    compare_chunks(doc_id, text, chunks10, "Overlap 10")
    compare_chunks(doc_id, text, chunks_sentence, "Sentence-aware")
print("\n" + "=" * 50)
print("EDGE CASE TESTS")
empty_result = fixed_chunks("TEST", "", 40, 0)
print("\nEmpty text result:", empty_result)
short_text = "This is a short document with only a few words."
short_result = fixed_chunks("TEST", short_text, 40, 0)
print("\nShort document:")
print("Number of chunks:", len(short_result))
print("Chunk text:", short_result[0]["text"])
try:
    fixed_chunks("TEST", "This is a test document.", 40, 40)
except ValueError as error:
    print("\nInvalid overlap test:", error)
long_sentence = " ".join(["student"] * 45) + "."
long_result = sentence_chunks("TEST", long_sentence, 40)
print("\nLong sentence test:")
for chunk in long_result:
    print("Chunk ID:", chunk["id"])
    print("Word count:", len(get_words(chunk["text"])))
    print("Text:", chunk["text"])
test_sentence = "Dr. Ali explained the rule. Students followed it."
print("\nAbbreviation test:")
print("Original text:", test_sentence)
print("Detected sentences:")
for start, end in split_sentences(test_sentence):
    print(test_sentence[start:end])
