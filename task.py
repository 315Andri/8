# Завдання 1: видалити всі цифри з рядка
text = input("Введіть рядок: ")

result = ""
for symbol in text:
    if not symbol.isdigit():
        result = result + symbol

print("Рядок без цифр:", result)


# Завдання 2: яка літера найчастіше зустрічається у прізвищі
surname = input("Введіть ваше прізвище: ").lower()

counts = {}
for letter in surname:
    if letter.isalpha():
        if letter in counts:
            counts[letter] += 1
        else:
            counts[letter] = 1

if len(counts) == 0:
    print("У прізвищі немає літер")
else:
    best_letter = max(counts, key=counts.get)
    print("Найчастіша літера:", best_letter, "- зустрічається", counts[best_letter], "раз(и)")