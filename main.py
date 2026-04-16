import json

FILE = "users.json"

# ================= FILE =================
def load_users():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return {}

def save_users(users):
    with open(FILE, "w") as f:
        json.dump(users, f)

# ================= CLASS =================
class User:
    def __init__(self, username, password, balance=0):
        self.username = username
        self.password = password
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Pul qo‘shildi ✅")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Pul yechildi 💸")
        else:
            print("Yetarli mablag‘ yo‘q ❌")

    def show_balance(self):
        print("Balans:", self.balance)

# ================= AUTH =================
def register(users):
    username = input("Login: ")
    password = input("Parol: ")

    if username in users:
        print("Bunday foydalanuvchi bor ❌")
        return

    users[username] = {
        "password": password,
        "balance": 0
    }

    save_users(users)
    print("Ro‘yxatdan o‘tildi ✅")

def login(users):
    username = input("Login: ")
    password = input("Parol: ")

    if username in users and users[username]["password"] == password:
        data = users[username]
        return User(username, password, data["balance"])
    else:
        print("Xato login yoki parol ❌")
        return None

# ================= MENU =================
def user_menu(user, users):
    while True:
        print("\n1. Balans\n2. Pul qo‘shish\n3. Pul yechish\n4. Chiqish")
        t = input("Tanla: ")

        if t == "1":
            user.show_balance()

        elif t == "2":
            amount = int(input("Summa: "))
            user.deposit(amount)

        elif t == "3":
            amount = int(input("Summa: "))
            user.withdraw(amount)

        elif t == "4":
            # save
            users[user.username]["balance"] = user.balance
            save_users(users)
            break

# ================= MAIN =================
def main():
    users = load_users()

    while True:
        print("\n1. Register\n2. Login\n3. Exit")
        t = input("Tanla: ")

        if t == "1":
            register(users)

        elif t == "2":
            user = login(users)
            if user:
                user_menu(user, users)

        elif t == "3":
            break

main()
