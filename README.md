# Rule-Based-Chatbot
Rule Based Chatbot using python

## Project Overview

This project implements a simple **Rule-Based Chatbot** using Python. The chatbot interacts with users through a text-based terminal interface and generates responses based on predefined rules, keywords, and pattern matching.

It uses conditional statements and regular expressions to identify user intents and provide appropriate responses without requiring external AI models or API connections.

## Objectives

- Build a simple chatbot using predefined rules, keywords, and conditional patterns.
- Accept user input, clean text, and match keywords using pattern matching.
- Generate responses based on if-then rules and intent mappings.
- Maintain a coherent text-based conversational flow through the terminal.

## Features

- **Interactive Conversation:** Allows users to communicate with the chatbot through the terminal.
- **Text Preprocessing:** Converts input to lowercase, removes unnecessary punctuation, and handles extra spaces.
- **Pattern Matching:** Uses Python's regular expression module to identify keywords and phrases.
- **Intent Recognition:** Identifies predefined intents such as greetings, farewells, and questions about Python.
- **Rule-Based Responses:** Generates appropriate responses using predefined conditions and mappings.
- **Basic User Memory:** Remembers the user's name during the current conversation session.
- **Exit Functionality:** Ends the conversation when the user enters a goodbye command.

## Technologies Used

- Python 3
- Regular Expressions (`re` module)
- Conditional Statements (`if`, `elif`, `else`)
- Functions
- Dictionaries and Lists
- Loops (`while`)

## Project Structure

```text
rule-based-chatbot/
│
├── rule_based_chatbot.py
├── README.md
```

## How It Works

The chatbot follows a simple rule-based processing workflow:

1. **User Input:** Accepts a message from the user through the terminal.
2. **Text Cleaning:** Converts the input into lowercase and removes unnecessary punctuation and spaces.
3. **Pattern Matching:** Searches for predefined keywords and phrases using regular expressions.
4. **Intent Identification:** Determines the intent associated with the matched pattern.
5. **Response Generation:** Selects an appropriate predefined response using conditional logic.
6. **Conversation Management:** Continues interacting with the user until a goodbye command is detected.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/sethmini-ruwinthi/rule-based-chatbot.git
```

### 2. Navigate to the Project Directory

```bash
cd rule-based-chatbot
```

### 3. (Optional) Create a Virtual Environment

```bash
python -m venv env
```

Activate the environment:

**Windows:**
```bash
env\Scripts\activate
```

**Linux / macOS:**
```bash
source env/bin/activate
```

### 4. Run the Chatbot

```bash
python rule_based_chatbot.py
```

No additional Python packages are required because the project uses Python's built-in `re` module.

## Example Conversation

```text
===================================
       PYTHON RULE-BASED BOT
===================================

Bot: Hello! Welcome to my chatbot.
Bot: Type 'bye' to exit.

You: Hello!
Bot: Hello! How can I help you?

You: My name is Alex
Bot: Nice to meet you, Alex!

You: What is my name?
Bot: Your name is Alex.

You: Tell me about Python
Bot: Python is a popular programming language used
in web development, automation, and data science.

You: Thank you
Bot: You're welcome!

You: Bye
Bot: Goodbye! Have a nice day.
```

## Limitations

- The chatbot can only recognize predefined keywords and patterns.
- It cannot understand complex or unfamiliar sentences.
- Responses are selected from predefined response mappings.
- User information is stored only during the current execution session.
- It does not use machine learning or natural language understanding models.

## Future Improvements

- Add more intents, keywords, and response patterns.
- Implement multiple responses for each intent.
- Develop a graphical user interface using Tkinter.
- Add conversation history and improved context management.
- Integrate more advanced natural language processing techniques.

## Learning Outcomes

Through this project, I gained practical experience in:

- Developing interactive Python applications.
- Processing and cleaning user input.
- Applying regular expressions for pattern matching.
- Implementing rule-based intent recognition.
- Using conditional logic to generate dynamic responses.
- Managing conversational flow using loops and functions.
