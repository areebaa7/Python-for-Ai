# Day 01 — Python Fundamentals for AI Engineering

## Overview

This exercise is part of Phase 01 (Python & Backend Engineering), Week 01 of my five-month AI Engineering roadmap.

The goal is to practise Python data structures, functions, loops, conditions, sorting, list operations, and mutability through small examples related to AI applications.

## Learning objectives

- Work with lists and dictionaries.
- Read values from dictionaries using keys.
- Write functions with parameters and return values.
- Use loops and conditional statements to process data.
- Understand list mutability and create a new list without changing the original.
- Extract unique values while preserving their order.
- Group records by a dictionary key.
- Sort a list of dictionaries using `sorted()` and `lambda`.
- Trim conversation history using a simple word budget.

## Exercises

### 1. `build_message(role, content)`

Creates and returns a dictionary containing a message's role and content.

**Key learning:** Dictionary literals use key-value pairs. Returning a dictionary lets other parts of an application use a consistent message structure.

### 2. `add_message(history, message)`

Returns a new list containing the existing history plus the new message.

**Key learning:** `history + [message]` creates a new list. It does not append to or mutate the original `history` list.

### 3. `count_roles(history)`

Loops through the messages, reads each message's `role`, and counts how often each role appears.

**Key learning:** Use a dictionary as a counter. Check whether a key exists before incrementing it, or use `counts.get(role, 0) + 1`.

### 4. `unique_sources(chunks)`

Extracts each chunk's `source` and adds it to a result list only if it has not already been included.

**Key learning:** `if source not in sources` prevents duplicates, while a list preserves the order in which sources first appear.

### 5. `group_by_source(chunks)`

Builds a dictionary where each source maps to a list of the text values belonging to that source.

**Key learning:** Dictionaries can group related records. Check whether a key exists; if not, initialise it with an empty list, then append the text.

### 6. `top_k(chunks, k=2)`

Sorts chunks by their `score` from highest to lowest and returns the first `k` chunks.

**Key learning:** `sorted()` returns a new sorted list. `key=lambda chunk: chunk["score"]` tells Python which dictionary value to sort by, `reverse=True` sorts in descending order, and `[:k]` selects the first `k` items.

### 7. `trim_history(history, max_words)`

Walks through messages from newest to oldest, counts the words in each message's content, and keeps messages while the total stays within the word limit. It reverses the kept messages before returning them so their original chronological order is restored.

**Key learning:** `reversed()` supports reverse iteration without changing the original list, `split()` separates text into words, `len()` counts them, `break` exits the loop, and `reverse()` restores the order of the collected messages.

## Key takeaways

1. A **list** stores an ordered collection of items; a **dictionary** stores key-value pairs.
2. A list can contain dictionaries, which is a common way to represent chat messages and retrieved document chunks.
3. Use `message["role"]` or `chunk["source"]` to access dictionary values.
4. A `for` loop processes each item in a collection.
5. An `if` statement lets a function make decisions based on the data.
6. `.append()` adds an item to an existing list.
7. `sorted()` creates a new sorted list, whereas `.sort()` changes the original list in place.
8. List slicing, such as `items[:2]`, selects a portion of a list.
9. `reversed()` iterates over a sequence from the end to the beginning without mutating it.
10. Mutability matters: understand whether an operation changes an existing object or returns a new one.
11. The `trim_history` exercise uses a word count as a simple budget. Real LLM context windows are measured in tokens, so production applications should use an appropriate tokenizer rather than ordinary word counts.

## Running the exercises

Save the Python functions and their assertions in `main.py`, then run:

```bash
python main.py
```

The assertions should pass before marking the exercise complete.

## Scope and limitations

These are foundational practice functions, not production-ready conversation or retrieval components. For example, `trim_history` counts whitespace-separated words rather than model tokens, and its simple `break` strategy assumes messages are considered from newest to oldest.

## Progress

- [x] Practised Python lists and dictionaries
- [x] Practised functions, loops, and conditions
- [x] Practised sorting and list slicing
- [x] Explored mutability and preserving original order
- [x] Run all assertions locally
- [x] Commit and push the completed work to GitHub
