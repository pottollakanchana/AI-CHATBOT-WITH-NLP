from nltk.chat.util import Chat, reflections

pairs = [
    [r"hi|hello|hey", ["Hello!", "Hi there!"]],
    [r"how are you", ["I'm fine, thank you!"]],
    [r"what is your name", ["I am an NLP chatbot."]],
    [r"what can you do", ["I can respond to simple queries."]],
    [r"bye|exit|quit", ["Goodbye!"]],
    [r"(.*)", ["Sorry, I didn't understand that."]]
]

chatbot = Chat(pairs, reflections)

print("Chatbot is ready! Type 'bye' to exit.\n")
chatbot.converse()