while True:
    system = input("Type 'quit' to stop: ")
    if system.lower() == "quit":
        print("Goodbye 👋")
        break

    height = float(input("Please enter your height (cm): "))
    credits = float(input("Enter your credits (min 10): "))

    if height >= 137 and credits >= 10:
        print("🎉 Enjoy the ride!")
    elif credits >= 10 and height < 137:
        print("❌ You are not tall enough to ride.")
    elif height >= 137 and credits < 10:
        print("❌ You don't have enough credits.")
    else:
        print("❌ Sorry, you have not met either requirement.")
