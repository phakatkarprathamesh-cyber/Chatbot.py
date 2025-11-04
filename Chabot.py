# Simple Chatbot by Prathamesh Phakatkar

print("Hello! I'm ChatBot 🤖")
print("Type 'bye' to end the chat.\n")

while True:
    user_input = input("You: ").lower()

    if user_input in ["hi", "hello", "hey"]:
        print("ChatBot: Hello there! How can I help you?")
    elif "name" in user_input:
        print("ChatBot: My name is ChatBot, created by Prathamesh!")
    elif "how are you" in user_input:
        print("ChatBot: I'm just a program, but I'm doing great! How about you?")
    elif "weather" in user_input:
        print("ChatBot: I can’t check the weather yet, but it’s always sunny inside the code ☀️")
    elif "your creator" in user_input:
        print("ChatBot: I was created by Prathamesh Phakatkar during his BCA studies.")
    elif "bye" in user_input:
        print("ChatBot: Goodbye! Have a nice day 😊")
        break
    else:
        print("ChatBot: Sorry, I didn't understand that. Can you rephrase?")
        