def chatbot_response(user_input):
    user_input = user_input.lower().strip()
    
    if user_input in ["hello", "hi", "hey"]:
        return "Hi! How can I help you today?"
    elif user_input in ["how are you", "how are you?"]:
        return "I'm fine, thanks! What about you?"
    elif user_input in ["i am fine", "good", "great"]:
        return "Glad to hear that!"
    elif user_input in ["what is your name", "who are you"]:
        return "I am a simple rule-based Python Chatbot."
    elif user_input in ["bye", "exit", "quit"]:
        return "Goodbye! Have a great day!"
    else:
        return "Sorry, I didn't understand that. Try saying 'hello', 'how are you', or 'bye'."

def main():
    print("Chatbot: Hello! Type 'bye' to exit.")
    while True:
        user_message = input("You: ")
        reply = chatbot_response(user_message)
        print(f"Chatbot: {reply}")
        
        if user_message.lower().strip() in ["bye", "exit", "quit"]:
            break

if __name__ == "__main__":
    main()