try:
    username = input("Enter username: ").strip()
    age = int(input("Enter age: "))

    if username == "" or age < 0:
        raise ValueError("Invalid input")

    with open("users.txt", "a") as file:
        file.write(f"{username} - {age}\n")

    print("\nSaved users:")
    with open("users.txt", "r") as file:
        print(file.read())

except ValueError:
    print("\nInvalid input. Please enter a valid username and age.")

except Exception as e:
    print(f"\nAn error occurred: {e}")

finally:
    print("System complete.")