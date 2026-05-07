print("🤖 ChatBot: Hello! I am your assistant.")
name = input("🤖 ChatBot: What is your name?\n")

print("🤖 ChatBot: Nice to meet you,", name)

age = input("🤖 ChatBot: How old are you?\n")

print("🤖 ChatBot: Wow! You are", age, "years old.")

while True:

    print("\n🤖 ChatBot Menu")
    print("1. Greeting")
    print("2. About College")
    print("3. Course Info")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        print("🤖 ChatBot: Hello! Hope you are doing well.")

    elif choice == '2':
        print("🤖 ChatBot: Our college offers various technical courses.")

    elif choice == '3':
        print("🤖 ChatBot: AI, Data Science, and Computer Engineering are popular courses.")

    elif choice == '4':
        print("🤖 ChatBot: Goodbye", name)
        break

    else:
        print("🤖 ChatBot: Invalid choice!")