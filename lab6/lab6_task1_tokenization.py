import re
texts = [
    "AI Search!", 
    "I can't log in.", 
    "Contact us at student@gmail.com", 
    "My course code is CS4944",  
    "", 
"\u0622\u062c \u0645\u0648\u0633\u0645 \u0628\u06c1\u062a \u0627\u0686\u06be\u0627 \u06c1\u06d2"]
print("Whitespace vs Regex Tokenizer")
for text in texts:
    whitespace_tokens = text.split()
    regex_tokens = re.findall(r"\w+", text, re.UNICODE)
    print("\nText:", text)
    print("Whitespace tokens:", whitespace_tokens)
    print("Count:", len(whitespace_tokens))
    print("Regex tokens:", regex_tokens)
    print("Count:", len(regex_tokens))
print("\n===Model Tokenizer part===")
try:
    import tiktoken
    tokenizer = tiktoken.get_encoding("cl100k_base")
    for text in examples:
        token_ids = tokenizer.encode(text)
        token_texts = [tokenizer.decode([tid]) for tid in token_ids]

        print("\nText:", text)
        print("Model tokens:", token_texts)
        print("Count:", len(token_ids))
except ImportError:
    print("tiktoken is not installed so this part is skipped")
print("""
What I noticed:s
1. Whitespace just splits on space, so "Search!" keeps the "!" with it.
   Regex removes the punctuation and only gives the words.
2. Whitespace keeps "can't" and the email as one token.
   Regex keeps "can't" fine but breaks the email into
   student, gmail, com.
   Model tokenizer breaks words even more, like "can't" becomes "can" and "'t".
3. If we lowercase or normalize the text before tokenizing, the meaning can change.
   Like CS4944 and cs4944 can look different, and in Urdu if we remove
   diacritics the meaning of a word can totally change.
This regex is just a simple try, it is not a proper multilingual tokenizer.
Every language needs a different kind of tokenizer.
""")

