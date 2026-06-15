import spacy

nlp = spacy.load("en_core_web_sm")

print("🤖 SpaCy NLP Chatbot is ready! Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Bot: Goodbye!")
        break

    doc = nlp(user_input.lower())

    # Simple intent detection using keywords
    if "hello" in user_input or "hi" in user_input:
        print("Bot: Hello! How can I help you?")
    
    elif "name" in user_input:
        print("Bot: I am an AI chatbot built using spaCy NLP.")
    
    elif "how are you" in user_input:
        print("Bot: I'm just code, but I'm working perfectly!")
    
    elif "help" in user_input:
        print("Bot: I can answer simple questions using NLP.")
    
    else:
        print("Bot: I understood your sentence but I don't have a response for that.")