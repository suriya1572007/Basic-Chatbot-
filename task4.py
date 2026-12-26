
import datetime

def chatbot():
    print("=" * 45)
    print("       WELCOME TO PYTHON CHATBOT")
    print("=" * 45)

    print("Chatbot: Hello! I am your virtual assistant.")
    print("Chatbot: You can ask me simple questions.")
    print("Chatbot: Type 'help' to see available commands.")
    print("Chatbot: Type 'bye' to exit.")

    while True:
        user = input("\nYou: ").lower().strip()

        if user == "hello" or user == "hi":
            print("Bot: Hi! Nice to meet you.")

        elif user == "how are you":
            print("Bot: I'm fine, thanks! How about you?")

        elif user == "what is your name":
            print("Bot: My name is Python Bot.")

        elif user == "who created you":
            print("Bot: I was created using Python programming.")

        elif user == "what can you do":
            print("Bot: I can answer simple predefined questions.")

        elif user == "good morning":
            print("Bot: Good morning! Have a great day.")

        elif user == "good afternoon":
            print("Bot: Good afternoon! How can I help you?")

        elif user == "good evening":
            print("Bot: Good evening! Welcome.")

        elif user == "time":
            current_time = datetime.datetime.now()
            print("Bot: Current time is", current_time.strftime("%H:%M:%S"))

        elif user == "date":
            today = datetime.date.today()
            print("Bot: Today's date is", today)

        elif user == "help":
            print("\nAvailable Commands:")
            print("1. hello")
            print("2. how are you")
            print("3. what is your name")
            print("4. who created you")
            print("5. what can you do")
            print("6. good morning")
            print("7. good afternoon")
            print("8. good evening")
            print("9. time")
            print("10. date")
            print("11. thank you")
            print("12. bye")

        elif user == "thank you":
            print("Bot: You're welcome! Happy to help.")

        elif user == "bye":
            print("Bot: Goodbye! Have a wonderful day.")
            print("Bot: Thank you for chatting with me.")
            break

        elif user == "":
            print("Bot: Please enter something.")

        else:
            print("Bot: Sorry, I don't understand that.")
            print("Bot: Type 'help' to see available commands.")

    print("=" * 45)
    print("       CHAT SESSION ENDED")
    print("=" * 45)


# Start the chatbot
chatbot()
