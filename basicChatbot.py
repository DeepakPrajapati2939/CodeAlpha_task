import re

# Function to save chat history
def save_chat(user, bot):
    with open("chat_history.txt", "a") as file:
        file.write(f"You: {user}\n")
        file.write(f"Bot: {bot}\n\n")

print("=" * 40)
print("      Welcome to Simple Chatbot")
print("Type 'bye' to exit the chatbot.")
print("=" * 40)

while True:
    user_input = input("You: ").strip().lower()

    # Remove extra spaces and symbols
    user_input = re.sub(r'[^a-zA-Z0-9 ]', '', user_input)

    if user_input == "hello" or user_input == "hi":
        bot_reply = "Hi! Nice to meet you."

    elif user_input == "how are you":
        bot_reply = "I'm fine, thanks! How are you?"

    elif user_input == "what is your name":
        bot_reply = "I am a simple Python chatbot."

    elif user_input == "who created you":
        bot_reply = "I was created using Python."

    elif user_input == "help":
        bot_reply = "You can say: hello, how are you, what is your name, bye."

    elif user_input == "bye":
        bot_reply = "Goodbye! Have a great day."
        print("Bot:", bot_reply)
        save_chat(user_input, bot_reply)
        break

    else:
        bot_reply = "Sorry! I don't understand that."

    print("Bot:", bot_reply)

    # Save conversation
    save_chat(user_input, bot_reply)