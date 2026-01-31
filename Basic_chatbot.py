

"""
Basic Rule-Based Chatbot
Author: Sakhawat Ali
Description:
This is a simple rule-based chatbot that responds to
basic user inputs such as greetings and exit commands.
"""

def chatbot_response(user_input):
   

    user_input = user_input.lower()

    if user_input in ["hello", "hi", "hey"]:
        return "Hello! How can I help you?"

    elif user_input in ["how are you", "how are you?"]:
        return "I'm doing great, thank you for asking!"

    elif user_input in ["what is your name", "your name"]:
        return "I am a simple Python chatbot."

    elif user_input in ["bye", "exit", "quit"]:
        return "Goodbye! Have a nice day!"

    else:
        return "Sorry, I didn't understand that."

# -----------------------------
# MAIN PROGRAM LOOP
# -----------------------------
print("🤖 Chatbot is running (type 'bye' to exit)")

while True:
    user_message = input("You: ")

    response = chatbot_response(user_message)
    print("Bot:", response)

    # Exit condition
    if user_message.lower() in ["bye", "exit", "quit"]:
        break
