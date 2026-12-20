"""Academic practice project: intent-based chatbot starter."""

INTENTS = {
    "greeting": (["hello", "hi", "hey"], "Hello! How can I help you today?"),
    "timings": (["timing", "open", "hours"], "College office hours are 9 AM to 5 PM, Monday to Saturday."),
    "fees": (["fee", "fees", "payment"], "Please check the fees section or contact the accounts office for your course fee."),
    "password": (["password", "login", "reset"], "Use Forgot Password on the login page, or contact IT support if your account is locked."),
}

def respond(message):
    text = message.lower()
    for intent, (keywords, reply) in INTENTS.items():
        if any(word in text for word in keywords):
            return intent, reply
    return "fallback", "Sorry, I did not understand. Please rephrase or contact support."

if __name__ == "__main__":
    for question in ["hello", "what are college timings", "I forgot my password", "xyz"]:
        print(question, "->", respond(question))
