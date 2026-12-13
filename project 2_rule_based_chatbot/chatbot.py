import re
import random

# Define chatbot responses
responses = {
    "greeting": [
        "Hello! Welcome to my chatbot.",
        "Hi! How can I help you?"
    ],

    "ai": [
        "AI stands for Artificial Intelligence.",
        "Artificial Intelligence enables machines to perform tasks that normally require human intelligence."
    ],

    "python": [
        "Python is a popular programming language.",
        "Python is used in AI, web development, and data analysis."
    ],

    "education": [
        "Education helps us gain knowledge and skills.",
        "Keep learning and improving your skills!"
    ],

    "thanks": [
        "You're welcome!",
        "Happy to help!"
    ],

    "goodbye": [
        "Goodbye! Have a nice day!",
        "See you again. Thank you for chatting!"
    ]
}


# Recognize user intent using keywords
def recognize_intent(message):
    message = message.lower().strip()

    if re.search(r"\b(hello|hi|hey)\b", message):
        return "greeting"

    elif re.search(r"\b(ai|artificial intelligence)\b", message):
        return "ai"

    elif re.search(r"\b(python|programming)\b", message):
        return "python"

    elif re.search(r"\b(education|study|learning)\b", message):
        return "education"

    elif re.search(r"\b(thanks|thank you)\b", message):
        return "thanks"

    elif re.search(r"\b(bye|goodbye|exit|quit)\b", message):
        return "goodbye"

    else:
        return "unknown"


# Main chatbot function
def chatbot():
    print("=" * 45)
    print("       AI INTERN RULE-BASED CHATBOT")
    print("=" * 45)
    print("Ask me about AI, Python, or education.")
    print("Type 'bye' to end the conversation.")
    print()

    while True:
        user_message = input("You: ")

        # Handle empty input
        if not user_message.strip():
            print("Bot: Please enter a message.")
            continue

        # Identify intent
        intent = recognize_intent(user_message)

        # Generate a response
        if intent == "unknown":
            print(
                "Bot: Sorry, I don't understand that. "
                "Try asking about AI, Python, or education."
            )
        else:
            print("Bot:", random.choice(responses[intent]))

        # Exit the conversation
        if intent == "goodbye":
            break


# Run the chatbot
if __name__ == "__main__":
    chatbot()