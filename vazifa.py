while True:
    ism = input("Ismingizni kiriting (to'xtatish uchun 'stop' yozing): ")
    if ism.lower() == "stop":
        print("Dastur to'xtatildi.")
        break
    print(f"Salom, {ism}!")
