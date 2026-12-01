ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
TEENS = ["ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]

def below_hundred(n):
    if n < 10:
        return ONES[n]
    if n < 20:
        return TEENS[n - 10]
    tens_word = TENS[n // 10]
    ones_digit = n % 10
    if ones_digit == 0:
        return tens_word
    return tens_word + " " + ONES[ones_digit]

def number_to_words(n):
    if n == 0:
        return "zero"

    parts = []

    if n >= 10000000:
        parts.append(number_to_words(n // 10000000) + " crore")
        n = n % 10000000

    if n >= 100000:
        parts.append(number_to_words(n // 100000) + " lakh")
        n = n % 100000

    if n >= 1000:
        parts.append(number_to_words(n // 1000) + " thousand")
        n = n % 1000

    if n >= 100:
        parts.append(ONES[n // 100] + " hundred")
        n = n % 100

    if n > 0:
        parts.append(below_hundred(n))

    return " ".join(parts)

while True:
    text = input("Type a number (or quit): ")
    if text.lower() == "quit":
        break
    if not text.isdigit():
        print("Please type a whole number, like 458320.")
        continue
    number = int(text)
    print(number_to_words(number))

print("Goodbye!")