# Basic Chatbot (CodeAlpha - Task 4)
import string


def tidy(message):
    # ignore capitals, punctuation and extra spaces
    message = message.lower().translate(str.maketrans("", "", string.punctuation))
    return " ".join(message.split())


def reply_to(message):
    message = tidy(message)
    if message in ("hello", "hi", "hey"):
        return "Hi!"
    elif message == "how are you":
        return "I'm fine, thanks!"
    elif message in ("what is your name", "whats your name"):
        return "I'm a small Python chatbot."
    elif message in ("thanks", "thank you"):
        return "You're welcome!"
    elif message == "help":
        return "Try: hello, how are you, what is your name, thanks, bye"
    elif message in ("bye", "goodbye"):
        return "Goodbye!"
    else:
        return "Sorry, I didn't get that. Type help to see what I know."


def main():
    print("Bot: Hey, type help for options or bye to leave.")
    while True:
        message = input("You: ")
        print("Bot:", reply_to(message))
        if tidy(message) in ("bye", "goodbye"):
            break


if __name__ == "__main__":
    main()
