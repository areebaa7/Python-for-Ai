"""Day 1: data structures, functions and mutability for AI apps."""

history = [
    {"role": "user", "content": "hi"},
    {"role": "assistant", "content": "hello there friend"},
    {"role": "user", "content": "explain rag"},
]

chunks = [
    {"text": "a", "source": "x.pdf", "score": 0.2},
    {"text": "b", "source": "y.pdf", "score": 0.9},
    {"text": "c", "source": "x.pdf", "score": 0.7},
]


# 1. Return a message dictionary with "role" and "content"
def build_message(role, content):
    return {"role":role, "content":content}


# 2. Return a NEW list with the message added. Don't change the old one.
def add_message(history, message):
    return history+[message]


# 3. Count messages per role, like {"user": 2, "assistant": 1}
def count_roles(history):
    count={}
    for message in history:
        role = message["role"]

        if role in count:
            count[role] += 1
        else:
            count[role] = 1

    return count

  #print(count_roles(history)) for testing 
# {'user': 2, 'assistant': 1}


# 4. List each source once, keeping the order
def unique_sources(chunks):
    sources = []
    for chunk in chunks:
        source = chunk["source"]
        if source not in sources:
            sources.append(source)
    return sources
#print(unique_sources(chunks))  for testing

# 5. Group texts by source, like {"x.pdf": ["a", "c"], ...}
def group_by_source(chunks):
    grouped = {}
    for chunk in chunks:
        source = chunk["source"]
        text = chunk["text"]

        if source not in grouped:
            grouped[source] = []
        grouped[source].append(text)

    return grouped


# 6. Return the k chunks with the highest score (hint: sorted with key=)
def top_k(chunks, k=2):
   sorted_chunks = sorted(
        chunks,
        key=lambda chunk: chunk["score"],
        reverse=True
    )
   return sorted_chunks[:k]


# 7. Keep the newest messages that fit in max_words, in original order
def trim_history(history, max_words):
    kept_messages = []
    total_words = 0

    for message in reversed(history):
        word_count = len(message["content"].split())

        if total_words + word_count > max_words:
            break

        kept_messages.append(message)
        total_words += word_count

    kept_messages.reverse()

    return kept_messages


assert build_message("user", "hi") == {"role": "user", "content": "hi"}
print("1 passed")

new = add_message(history, build_message("user", "thanks"))
assert len(new) == 4 and len(history) == 3
print("2 passed")

assert count_roles(history) == {"user": 2, "assistant": 1}
print("3 passed")

assert unique_sources(chunks) == ["x.pdf", "y.pdf"]
print("4 passed")

assert group_by_source(chunks) == {"x.pdf": ["a", "c"], "y.pdf": ["b"]}
print("5 passed")

assert [c["text"] for c in top_k(chunks)] == ["b", "c"]
print("6 passed")

assert trim_history(history, 5) == history[1:]
assert trim_history(history, 2) == history[2:]
print("7 passed. Day 1 done!")