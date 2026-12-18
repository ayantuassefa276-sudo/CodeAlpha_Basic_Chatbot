def chatbot_response(message):

    if message == "hello":
        return "Hi!"

    elif message == "how are you":
        return "I'm doing great!"

    elif message == "bye":
        return "Goodbye!"

    elif message == "what is your name":
        return "I'm CodeAlpha Bot! Nice to meet you."

    elif message == "what is your favorite subject":
        return "I enjoy learning about science and technology!"

    elif message == "good morning":
        return "Good morning! Have a wonderful day!"

    elif message == "good evening":
        return "Good evening! How was your day?"

    else:
        return "Sorry, I don't understand."


while True:

    message = input("You: ").strip().lower()

    if message == "":
        print("Bot: Please type something!")
        continue

    response = chatbot_response(message)

    print("Bot:", response)

    if message == "bye":
        break