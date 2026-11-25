with open("data/regulations.txt", "r", encoding="utf-8") as f:
    text = f.read()

print(type(text))
print(len(text))
print(text.splitlines()[0])
