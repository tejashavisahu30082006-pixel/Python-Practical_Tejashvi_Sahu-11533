
# Paragraph and Password Security Analyzer

paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")

# 1. Word and Sentence Count
words = paragraph.split()
sentences = paragraph.count('.') + paragraph.count('!') + paragraph.count('?')

print("\n========== TEXT REPORT ==========")
print("Word Count:", len(words))
print("Sentence Count:", sentences)

# 2. Character Breakdown
upper = lower = digits = special = spaces = 0

for ch in paragraph:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

print("\n========== CHARACTER BREAKDOWN ==========")
print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

# 3. Palindrome Words
palindromes = []

for word in words:
    clean = word.strip(".,!?;:").lower()
    if len(clean) > 1 and clean == clean[::-1]:
        palindromes.append(clean)

print("\nPalindrome Words:", palindromes)

# 4. Reversed Words
print("\nReversed Words:")
for word in words:
    print(word[::-1], end=" ")

# 5. Masked Preview
masked = ""
for word in words:
    if "@" in word:
        parts = word.split("@")
        masked += parts[0][:2] + "***@" + parts[1] + " "
    elif word.isdigit() and len(word) >= 6:
        masked += "*" * (len(word) - 4) + word[-4:] + " "
    else:
        masked += word + " "

print("\n\nMasked Preview:", masked)

# 6. Password Security Evaluation
score = 0

print("\n========== PASSWORD REPORT ==========")

if len(password) >= 10:
    print("1. Length >= 10: PASS")
    score += 1
else:
    print("1. Length >= 10: FAIL")

if any(ch.isupper() for ch in password) and any(ch.islower() for ch in password):
    print("2. Mixed Case: PASS")
    score += 1
else:
    print("2. Mixed Case: FAIL")

if any(ch.isdigit() for ch in password):
    print("3. Contains Digit: PASS")
    score += 1
else:
    print("3. Contains Digit: FAIL")

if any(not ch.isalnum() and not ch.isspace() for ch in password):
    print("4. Contains Symbol: PASS")
    score += 1
else:
    print("4. Contains Symbol: FAIL")

if " " not in password:
    print("5. No Spaces: PASS")
    score += 1
else:
    print("5. No Spaces: FAIL")

print("\nPassword Strength Score:", score, "/5")

if score == 5:
    print("Strength: Strong")
elif score >= 3:
    print("Strength: Moderate")
else:
    print("Strength: Weak")
