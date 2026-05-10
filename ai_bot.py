print("🤖 AI Bot (Offline) Ready!")
print("Type 'exit' to quit\n")

def bot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input:
        return "Hi there 👋"
    elif "how are you" in user_input:
        return "I'm just code, but I'm working fine 😄"
    elif "your name" in user_input:
        return "I'm your local Python bot 🤖"
    elif "math" in user_input:
        return "I can do math! Try: 2 + 2 = 4"
    elif "weather" in user_input:
        return "I can't access real weather yet 🌤️"
    else:
        return "I don't understand yet, but I'm learning..."

while True:
    msg = input("You: ")

    if msg.lower() == "exit":
        print("🤖 Bye!")
        break

    print("Bot:", bot_response(msg))