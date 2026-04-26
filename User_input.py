#Prince Godwin R. Garcia
#BSIT-IT1R2
#Exercise 3

#First user
try:
#write
    users = input("Enter The user name: ")
    age = int(input("Enter the user age: "))

    with open("users.txt", "w") as file:
        file.write(f"User Name: {users}\n")
        file.write(f"Users Age: {age}\n")


except ValueError:
    print("Invalid input. Please enter a valid age.")
except Exception as e:
    print(f"An error occurred: {e}")
    



try:
#read
    with open("users.txt", "r") as file:
        content = file.read()
        print("\n------User Information------\n")
        print(content)

except FileNotFoundError:
    print("The file users.txt was not found.")


finally:
    print("System complete.\n")





#Second user
try:
#append
    new_users = input("If you want to add a new user, enter the user name: ")
    new_age = int(input("Enter the user age: "))

    with open("users.txt", "a") as file:
        file.write(f"User Name: {new_users}\n")
        file.write(f"User Age: {new_age}\n")

except ValueError:
    print("Invalid input. Please enter a valid age.")
except Exception as e:
    print(f"An Error Occured: {e}")




try:
#read
    with open("users.txt", "r") as file:
        content = file.read()
        print("\n------User Information------\n")
        print(content)

except FileNotFoundError:
    print("The file users.txt was not found.")


finally:
    print("System complete.\n")





#Third user
try:
#append
    new_users = input("If you want to add a new user, enter the user name: ")
    new_age = int(input("Enter the user age: "))

    with open("users.txt", "a") as file:
        file.write(f"User Name: {new_users}\n")
        file.write(f"User Age: {new_age}\n")

except ValueError:
    print("Invalid input. Please enter a valid age.")
except Exception as e:
    print(f"An Error Occured: {e}")




try:
#read
    with open("users.txt", "r") as file:
        content = file.read()
        print("\n------User Information------\n")
        print(content)

except FileNotFoundError:
    print("The file users.txt was not found.")


finally:
    print("System complete.\n")




