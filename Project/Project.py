import re
import math
import difflib
import random

lastResult = None  # Store last calculation result
history = []       # Store calculation history

cold_jokes = [
    "Why don't scientists trust atoms? Because they make up everything!",
    "Why did the math book look sad? Because it had too many problems...",
    "Parallel lines have so much in common. It’s a shame they’ll never meet."
]

cheeky_comments = [
    "That was easy-peasy lemon squeezy! ",
    "Boom! Math magic at your service ",
    "Quick like a bunny! Here's your answer."
]

def parse_Calculate(text):
    global lastResult
    original_text = text  # Keep original for typo detection
    text = text.lower().strip()

    if text == "history":
        if history:
            return "\nYour Calculation History:\n" + "\n".join(history)
        else:
            return "No history yet! Try doing some calculations first~"

    # Smart Suggestion: Square detection
    square_match = re.search(r"square of (\d+(\.\d+)?)", text)
    if square_match:
        number = float(square_match.group(1))
        result = number ** 2
        lastResult = result
        history.append(f"square of {number} = {result}")
        return f"The square of {number} is {result}. {random.choice(cheeky_comments)}"

    # Define keyword replacements
    replacements = {
        "plus": "+", "加": "+", "tambah": "+", "add": "+",
        "minus": "-", "subtract": "-", "kurang": "-", "减": "-",
        "multiply": "*", "乘": "*", "darab": "*",
        "divide by": "/", "divide": "/", "除以": "/", "bahagi": "/",
        "power": "**"
    }

    for word, symbol in replacements.items():
        text = text.replace(word, symbol)

    # List of valid keywords for typo detection
    valid_keywords = list(replacements.keys()) + [
        "square", "square root", "sqrt", "factorial", "percent", "%"
    ]

    # Typo correction
    words = re.findall(r"\w+", original_text.lower())
    for word in words:
        if word not in valid_keywords:
            suggestion = difflib.get_close_matches(word, valid_keywords, n=1, cutoff=0.85)
            if suggestion:
                return f"Did you mean '{suggestion[0]}' instead of '{word}'? "

    # Use previous result
    if "last" in text and lastResult is not None:
        text = text.replace("last", str(lastResult))

    # Percentage calculation
    percent_match = re.search(r"(\d+(\.\d+)?)\s*(percent|%)\s+of\s+(\d+(\.\d+)?)", text)
    if percent_match:
        percent = float(percent_match.group(1))
        base = float(percent_match.group(4))
        result = percent * base / 100
        lastResult = result
        history.append(f"{percent}% of {base} = {result}")
        return f"The result is {result}. {random.choice(cheeky_comments)}"

    # Square root
    sqrt_match = re.search(r"(square root of|sqrt)\s*(\d+(\.\d+)?)", text)
    if sqrt_match:
        number = float(sqrt_match.group(2))
        result = math.sqrt(number)
        lastResult = result
        history.append(f"√{number} = {result}")
        return f"The square root of {number} is {result}. "

    # Factorial
    factorial_match = re.search(r"(factorial of|factorial)\s*(\d+)", text)
    if factorial_match:
        number = int(factorial_match.group(2))
        result = math.factorial(number)
        lastResult = result
        history.append(f"{number}! = {result}")
        return f"The factorial of {number} is {result}! "

    # General math expression
    valids = re.findall(r"[0-9\.]+|\+|\-|\*{1,2}|\/|\(|\)", text)
    if not valids or len(valids) < 3:
        return "Sorry, I couldn't understand that. Wanna try again? T_T "

    expression = ''.join(valids)

    try:
        result = eval(expression)
        lastResult = result
        history.append(f"{expression} = {result}")
        response = f"The result is {result}. {random.choice(cheeky_comments)}"

        if random.random() < 0.2:
            response += f"\nBy the way, here's a cold joke: {random.choice(cold_jokes)}"

        return response
    except Exception as e:
        return "Oops! Something went wrong: " + str(e)

# Main loop
print("Hi there! I'm Mia, your smart calculator assistant! \nType 'exit' to leave or just ask me some math! \nSo sad sia today still gonna work?.. TvT")

while True:
    userInput = input("You: ")
    if userInput.lower() in ["exit", "quit"]:
        print("Mia: Bye bye~ Stay smart! ")
        break
    response = parse_Calculate(userInput)
    print("Mia:", response)