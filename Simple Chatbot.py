def simple_chatbot():

    responses = {

        "hello": "Hi there! How can I help you today?",

        "hi": "Hello! Hope you're having a great day.",

        "how are you": "I'm just a bundle of code, but I'm functioning perfectly! How are you?",

        "what is your name": "I am a simple Python chatbot created for Task.",

        "bye": "Goodbye! Have a wonderful day ahead!",

        "goodbye": "See you later!"
    }

    print("--- Simple Rule-Based Chatbot ---")
    print("Type your message below. Type 'bye' or 'goodbye' to exit.\n")

    while True:

        user_input = input("You: ").strip().lower()

        found_response = False

        for pattern, response in responses.items():

            if pattern in user_input:

                print(f"Bot: {response}")

                found_response = True

                if pattern in ["bye", "goodbye"]:
                    return

                break

        if not found_response:

            print("Bot: I'm sorry, I don't understand that.")
            print("Try saying 'hello' or 'how are you'.")


if __name__ == "__main__":
    simple_chatbot()