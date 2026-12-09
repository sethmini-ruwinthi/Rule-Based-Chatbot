
import re

# Store basic conversation information
user_name = None

# 1. Clean user input
def clean_text(text):
    text = text.lower().strip()
    text = re.sub(r"[^\w\s]", "", text)
    text = re.sub(r"\s+", " ", text)
    return text

# 2. Define predefined intent patterns and responses
intents = {
    "greeting": {
        "patterns": [
            r"\bhi\b",
            r"\bhello\b",
            r"\bhey\b",
            r"\bgood morning\b",
            r"\bgood afternoon\b"
        ],
        "responses": [
            "Hello! How can I help you?",
            "Hi there! What would you like to know?"
        ]
    },

    "goodbye": {
        "patterns": [
            r"\bbye\b",
            r"\bgoodbye\b",
            r"\bsee you\b",
            r"\bexit\b",
            r"\bquit\b"
        ],
        "responses": [
            "Goodbye! Have a nice day.",
            "See you again!"
        ]
    },

    "thanks": {
        "patterns": [
            r"\bthanks\b",
            r"\bthank you\b",
            r"\bthx\b"
        ],
        "responses": [
            "You're welcome!",
            "Happy to help!"
        ]
    },

    "help": {
        "patterns": [
            r"\bhelp\b",
            r"\bwhat can you do\b"
        ],
        "responses": [
            "I can respond to greetings, answer simple questions "
            "about Python, and tell you about myself."
        ]
    },

    "about": {
        "patterns": [
            r"\bwho are you\b",
            r"\babout yourself\b",
            r"\bwhat are you\b"
        ],
        "responses": [
            "I am a simple rule-based chatbot built using Python."
        ]
    },

    "python": {
        "patterns": [
            r"\bpython\b",
            r"\blearn programming\b"
        ],
        "responses": [
            "Python is a popular programming language used "
            "in web development, automation, and data science."
        ]
    },

    "how_are_you": {
        "patterns": [
            r"\bhow are you\b",
            r"\bhow are you doing\b"
        ],
        "responses": [
            "I'm doing great! Thanks for asking.",
            "I'm fine. How can I help you?"
        ]
    }
}

# 3. Match user input with predefined patterns
def match_intent(user_input):

    for intent, details in intents.items():

        for pattern in details["patterns"]:

            if re.search(pattern, user_input):
                return intent

    return "unknown"

# 4. Generate a response based on the matched intent
def generate_response(user_input):

    global user_name

    # Remember the user's name
    name_match = re.search(r"\bmy name is ([a-z]+)\b", user_input)

    if name_match:
        user_name = name_match.group(1).capitalize()
        return f"Nice to meet you, {user_name}!"

    # Recognize a name question
    if re.search(r"\bwhat is my name\b", user_input):
        if user_name:
            return f"Your name is {user_name}."
        return "I don't know your name yet. Tell me: My name is ..."

    # Match the user's intent
    intent = match_intent(user_input)

    if intent == "goodbye":
        return "Goodbye! Have a nice day."

    elif intent in intents:
        return intents[intent]["responses"][0]

    else:
        return "Sorry, I don't understand that. Try asking something else."

# 5. Maintain a continuous conversation
def chatbot():

    print("===================================")
    print("       PYTHON RULE-BASED BOT")
    print("===================================")
    print("Bot: Hello! Welcome to my chatbot.")
    print("Bot: Type 'bye' to exit.")
    print()

    while True:

        user_input = input("You: ")

        # Clean the input
        cleaned_input = clean_text(user_input)

        # Handle empty input
        if not cleaned_input:
            print("Bot: Please enter a message.")
            continue

        # Generate a response
        response = generate_response(cleaned_input)

        print("Bot:", response)

        # End conversation
        if match_intent(cleaned_input) == "goodbye":
            break

# Run chatbot
if __name__ == "__main__":
    chatbot()