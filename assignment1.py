# Assignment 1 - Intro to Programming (solutions to all 15 questions)


# ---------- 1. Separate letters and numbers ----------
def q1():
    text = input("Enter a string with letters and numbers: ")
    letters = []
    numbers = []
    for ch in text:
        if ch.isalpha():
            letters.append(ch)
        elif ch.isdigit():
            numbers.append(int(ch))
    print(f'Word: "{"".join(letters)}", Sum: {sum(numbers)}')


# ---------- 2. Password check ----------
def q2():
    password = input("Enter a password: ")
    special = "@#$%^&*!?"
    has_upper = any(c.isupper() for c in password)
    has_special = any(c in special for c in password)
    if 8 <= len(password) <= 16 and has_upper and has_special:
        print("Password is Secure.")
    else:
        print("Password is NOT secure.")


# ---------- 3. Store discount ----------
def q3():
    price = float(input("Price: "))
    member = input("Member (Yes/No): ").strip().lower() == "yes"
    if price < 50:
        total = price
    elif price <= 100:
        total = price * 0.90
    else:
        total = price * 0.80
    if member:
        total *= 0.95
    print(f"Final Total: ${total:g}")


# ---------- 4. Common names ----------
def q4():
    list1 = [n.strip() for n in input("List 1: ").split(",")]
    list2 = [n.strip() for n in input("List 2: ").split(",")]
    common = [n for n in list1 if n in list2]
    print("Common names:", common)


# ---------- 5. Honor roll ----------
def q5():
    students = {'Sam': [95, 90, 92], 'Lina': [80, 85, 70], 'Omar': [100, 95, 91]}
    for name, scores in students.items():
        avg = sum(scores) / len(scores)
        line = f"{name}: Average {avg:.1f}"
        if avg > 90:
            line += " - Honor Roll"
        print(line)


# ---------- 6. Interleave two words ----------
def q6():
    w1 = input("Word 1: ")
    w2 = input("Word 2 (same length): ")
    if len(w1) != len(w2):
        print("Error: the words must have the same length.")
        return
    result = ""
    for a, b in zip(w1, w2):
        result += a + b
    print(f'"{result}"')


# ---------- 7. Digital root ----------
def q7():
    num = input("Enter a multi-digit number: ").strip()
    steps = []
    while len(num) > 1:
        total = sum(int(d) for d in num)
        steps.append(f"{'+'.join(num)}={total}")
        num = str(total)
    print(f"Digital Root: {num} ({', '.join(steps)})")


# ---------- 8. Frequency tuples ----------
def q8():
    numbers = [1, 1, 2, 3, 3, 3, 4]
    result = []
    for n in sorted(set(numbers)):
        result.append((n, numbers.count(n)))
    print(result)


# ---------- 9. Factorial divisible by sum ----------
def q9():
    n = int(input("Enter n: "))
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    total = sum(range(1, n + 1))
    if total != 0 and fact % total == 0:
        print(f"Factorial is {fact}, Sum is {total}. {fact} is divisible by {total}.")
    else:
        print(f"Factorial is {fact}, Sum is {total}. {fact} is not divisible by {total}.")


# ---------- 10. Shopping cart ----------
def q10():
    store = {'apple': 0.5, 'bread': 2.0, 'milk': 1.5}
    cart = []
    print("Commands: Add <item> | Remove <item> | Done")
    while True:
        command = input("> ").strip().lower().split()
        if not command:
            continue
        if command[0] == "done":
            break
        if len(command) < 2:
            print("Error: please give an item name.")
            continue
        action, item = command[0], command[1].strip("'\"")
        if action == "add":
            if item in store:
                cart.append(item)
            else:
                print(f"Error: '{item}' is not in the store.")
        elif action == "remove":
            if item in cart:
                cart.remove(item)
            else:
                print(f"Error: '{item}' is not in your cart.")
        else:
            print("Error: use Add, Remove, or Done.")
    total = sum(store[i] for i in cart)
    print(f"Total Bill: ${round(total, 2)}")


# ---------- 11. Sentence palindrome ----------
def q11():
    sentence = input("Enter a sentence: ")
    cleaned = sentence.replace(" ", "").lower()
    print(cleaned == cleaned[::-1])


# ---------- 12. Number square ----------
def q12():
    n = int(input("Enter n: "))
    for row in range(1, n + 1):
        print(" ".join([str(row)] * n))


# ---------- 13. Peaks ----------
def q13():
    numbers = [1, 5, 2, 6, 3]
    peaks = []
    for i in range(1, len(numbers) - 1):
        if numbers[i] > numbers[i - 1] and numbers[i] > numbers[i + 1]:
            peaks.append(numbers[i])
    print("Peaks:", peaks)


# ---------- 14. Flip a dictionary ----------
def q14():
    original = {'A': 1, 'B': 2, 'C': 1}
    flipped = {}
    for key, value in original.items():
        if value not in flipped:
            flipped[value] = []
        flipped[value].append(key)
    print(flipped)


# ---------- 15. Vowel indices ----------
def q15():
    text = input("Enter a string: ")
    result = {}
    for i, ch in enumerate(text.lower()):
        if ch in "aeiou":
            result.setdefault(ch, []).append(i)
    print(result)


if __name__ == "__main__":
    questions = {1: q1, 2: q2, 3: q3, 4: q4, 5: q5, 6: q6, 7: q7, 8: q8,
                 9: q9, 10: q10, 11: q11, 12: q12, 13: q13, 14: q14, 15: q15}
    choice = int(input("Which question do you want to run (1-15)? "))
    questions[choice]()
