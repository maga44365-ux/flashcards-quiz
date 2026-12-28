import time
import random


class App:
    def __init__(self):
        self.users = {}
        self.cards = []

    def checking(self,password):
        if len(password) < 5:
            return False
        return True

    def checkingu(self,username):
        if username in self.users:
            return False
        return True

    def register(self):
        username=input("Введите имя пользователя")
        if not self.checkingu(username):
            print("Введите другое имя пользователя")
            return
        password = input("Введите пароль")
        if not self.checking(password):
            print("Введите другой пароль больше 5 символов")
            return
        self.users[username]=password
        print("Вы зарегстрированы")
    def login(self):
        username=input()
        password=input()
        if self.users.get(username)==password:
            print("Вы вошли")
            return True
        else:
            print("Ошибка")
            return False

    def addcards(self):
        question=input()
        answer=input().lower()
        if answer and question:
            self.cards.append({"question":question,"answer":answer})
            print("Успешно")
        else:
            print("Ошибка")
    
    def randomchoice(self):
        if not self.cards:
            print("Карточек нету")
            return
        card=random.choice(self.cards)
        print(card["question"])
        input("Нажмите enter что бы увидеть ответ")
        print(card["answer"])
    def starting(self):
        if not self.cards:
            print("Ошибка! Добавьте карточки")
            return
        correct=0
        for i in range(len(self.cards)):
            cards=self.cards[i]
            print(cards["question"])
            start_time=time.time()
            answer=input("Ваш ответ")
            end_time=time.time()
            p=end_time-start_time
            if p>30:
                print("Время истекло! Прошло",p,"секунд")
                print("Ответ был",cards["answer"])
            else:
                if answer.lower()==cards["answer"]:
                    print("Правильно! Прошло",p,"секунд")
                    correct=correct+1
                else:
                    print("Неправильно! Прошло",p,"секунд")
        print("Викторина окончена ваш счет:",correct)
    def users_menu(self):
        print("1 зарегистрироваться")
        print("2 войти")
        print("3 добавить карточку")
        print("4 получить случайную карточку")
        print("5 начать игру")
        print("6 выйти")
        g=int(input())
        if g==1:
            self.register()
        elif g==2:
            self.login()
        elif g==3:
            self.addcards()
        elif g==4:
            self.randomchoice()
        elif g==5:
            self.starting()
        elif g == 6:
            print("Игра завершена")
            exit()
        else:
            print("ошибка")

app = App()

while True:
    app.users_menu()      