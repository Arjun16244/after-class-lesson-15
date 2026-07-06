userinput= str(input("enter Yes if you want to shut down system else enter no:"))
def shutdown(user_input):

    if user_input == "Yes":
        print("shutting down")

    elif user_input == "no":
        print("abort shut down")

    else:
        print("sorry")


shutdown("Yes")