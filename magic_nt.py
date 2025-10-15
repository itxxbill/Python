print("Welcome to Escape from Cyber City!")
print("I am Byte, your guide in this world.\n")

name = input("What is your name? ")
print("Hello, " + name + "! Let’s begin your adventure.\n")

print("Task 1: You find a locked computer.")
answer = input("Do you want to try to open it? (yes or no): ")

if answer.lower() == "yes":
    print("Hint: The password is something humans value the most.")
    password = input("Enter the password: ")
    if password.lower() == "freedom":
        print("The computer unlocks! You pass Task 1.")
    else:
        print("Wrong password! The computer stays locked.")
else:
    print("You walk away from the computer. Maybe next time.\n")

print("\nGood job, " + name + "! That’s the end of this short demo.")
