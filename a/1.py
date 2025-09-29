def ceasar(text, shift, decrypt=False):
    shift = -shift if decrypt else shift
    text = text.lower()
    result = []
    for s in text:
        current_char = ord("a") + (ord(s) + shift - ord("z")) - 1 if ord(s) + shift > ord("z") else ord(s) + shift
        result.append(chr(current_char))
    return "".join(result)

print(ceasar("xyz", 1, True))
