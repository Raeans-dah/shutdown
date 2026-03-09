def shutdown_computer():
    print("The computer has shut down.")

def keep_running():
    print("The computer is still running.")

def check_tasks():
    tasks = input("Are all the tasks done? (yes/no): ")

    if tasks == "yes":
        choice = input("Do you want to shut down the computer? (yes/no): ")
    else:
        choice = input("Tasks are not done. Do you still want to shut down the computer? (yes/no): ")

    if choice == "yes":
        shutdown_computer()
    else:
        keep_running()

check_tasks()