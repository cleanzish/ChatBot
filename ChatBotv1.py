import random
import sys


class ChatBot:
    style = "дружній"

    jokes = [
        "Мій комп'ютер настільки повільний, що навіть зависає в думках", "Хотів стати програмістом, але поки що програмую тільки свої відмазки", "Мій режим сну настільки збитий, що навіть голуби питають, котра година", "Якщо лінь була б олімпійським видом спорту, я б не прийшов на змагання", "Купив розумні ваги, тепер вони самі зі мною не розмовляють", "Життя як Windows: постійно щось оновлюється, але краще не стає", "Я не туплю, я просто завантажую думки через повільний інтернет", "Хотів узяти себе в руки, але руки теж були зайняті телефоном", "Моя продуктивність настільки низька, що навіть калькулятор втомився рахувати мої спроби", "Планував змінити життя з понеділка, але понеділок попросив не втягувати його в це"
    ]

    commands = {
        "exit": ["вихід", "exit", "q", "quit"],
        "joke": ["жарт", "joke"],
        "hello": ["привіт", "hello", "добрий день"]
    }

    def __init__(self, name: str = "larpiti"):
        self.name = name
        print(f"Hey, it's me, it's {self.name} ask me anything")

    def analyze(self, user_text):
        user_text = user_text.lower()

        for command, words in self.commands.items():
            for word in words:
                if word in user_text:
                    return command

        return "unknown"

    def do_joke(self):
        print(f"{self.name}: {random.choice(self.jokes)}")

    def do_greetings(self):
        print(f"{self.name}: Hello!")

    def do_exit(self):
        print(f"{self.name}: Bye!")
        sys.exit(0)

    def do_unknown(self):
        print(f"{self.name}: ой, я тебе не зрозумів")

    def get_response(self, user_text):
        command = self.analyze(user_text)

        if command == "joke":
            self.do_joke()
        elif command == "hello":
            self.do_greetings()
        elif command == "exit":
            self.do_exit()
        else:
            self.do_unknown()

        return command


chat_bot = ChatBot(name="larpiti")

while True:
    user_text = input("Ти: ")
    chat_bot.get_response(user_text)
