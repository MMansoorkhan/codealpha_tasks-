import random
import re


class SimpleChatbot:
    def __init__(self):
        self.name = "KimiBot"
        self.responses = {
            "greeting": [
                "Hello there! 👋",
                "Hi! Nice to meet you!",
                "Hey! How's it going?",
                "Greetings, human!"
            ],
            "how_are_you": [
                "I'm doing great, thanks for asking! 🤖",
                "I'm fine! Just processing some data...",
                "All systems operational! How about you?",
                "Never better! Ready to chat!"
            ],
            "goodbye": [
                "Goodbye! Have a great day! 👋",
                "See you later!",
                "Bye! Come back soon!",
                "Farewell, friend!"
            ],
            "name": [
                f"I'm {self.name}, your friendly chatbot!",
                "You can call me KimiBot!",
                f"The name's {self.name}. Nice to meet you!"
            ],
            "help": [
                "I can chat about: greetings, how I'm doing, my name, or say goodbye!",
                "Try saying 'hello', 'how are you', 'what is your name', or 'bye'",
                "I'm a simple bot - just chat with me naturally!"
            ],
            "unknown": [
                "Hmm, I'm not sure I understand... 🤔",
                "Could you rephrase that?",
                "Interesting! Tell me more?",
                "I'm still learning - try asking something else!",
                "Sorry, I didn't catch that."
            ]
        }
        self.patterns = {
            r'\b(hi|hello|hey|greetings|howdy)\b': "greeting",
            r'\b(how are you|how\'?s it going|how do you do)\b': "how_are_you",
            r'\b(bye|goodbye|see you|later|exit|quit)\b': "goodbye",
            r'\b(your name|who are you|what are you)\b': "name",
            r'\b(help|what can you do|commands)\b': "help"
        }

    def get_intent(self, message):
        message = message.lower().strip()

        for pattern, intent in self.patterns.items():
            if re.search(pattern, message):
                return intent

        return "unknown"

    def get_response(self, intent):
        return random.choice(self.responses[intent])

    def chat(self):
        print(f"🤖 {self.name}: Hello! I'm {self.name}. Type 'bye' to exit.")
        print("-" * 50)

        while True:
            try:
                user_input = input("👤 You: ").strip()

                if not user_input:
                    continue

                intent = self.get_intent(user_input)
                response = self.get_response(intent)

                print(f"🤖 {self.name}: {response}")

                if intent == "goodbye":
                    break

            except KeyboardInterrupt:
                print(f"\n🤖 {self.name}: Goodbye! 👋")
                break


def main():
    bot = SimpleChatbot()
    bot.chat()


if __name__ == "__main__":
    main()