# Day 24 - Dictionaries
d = {"apple":2, "banana":3}
d["orange"] = 5
print(d.keys())
print(d.values())


# counting words
text = "a b a c a b"
counts = {}
for w in text.split():
    counts[w] = counts.get(w, 0) + 1
print(counts)
