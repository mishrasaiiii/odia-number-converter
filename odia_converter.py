from odia_words import ODIA_WORDS

def number_to_odia(n):
    if n == 0:
        return ODIA_WORDS[0]

    parts = []

    if n >= 10000000:
        parts.append(number_to_odia(n // 10000000) + " " + ODIA_WORDS[10000000])
        n = n % 10000000

    if n >= 100000:
        parts.append(number_to_odia(n // 100000) + " " + ODIA_WORDS[100000])
        n = n % 100000

    if n >= 1000:
        parts.append(number_to_odia(n // 1000) + " " + ODIA_WORDS[1000])
        n = n % 1000

    if n >= 100:
        parts.append(ODIA_WORDS[n // 100] + " " + ODIA_WORDS[100])
        n = n % 100

    if n > 0:
        parts.append(ODIA_WORDS[n])

    return " ".join(parts)

while True:
    text = input("Type a number (or quit): ")
    if text.lower() == "quit":
        break
    if not text.isdigit():
        print("Please type a whole number, like 4580.")
        continue
    number = int(text)
    print(number_to_odia(number))

print("Goodbye!")