import sys

name = input("Type in your name: ")

print(f"Hello there {name}!!")

hru = input("How are you doing today?: ")

print("""Well this program here will provide you the opportunity
to put down tasks that are needed to be done for today!
So lets get started""")

my_tasks = []

recurrent_tasks = input("Type in your first task!: \n")
my_tasks.append(recurrent_tasks)
print(my_tasks)
for num, task in enumerate(my_tasks, 1):
    print(f"{num}: {task}")

answer = input("Type 'c' for continue or 's' for stop: ").lower()

while answer == 'c':
    recurrent_tasks = input("Type in another task!: \n")
    my_tasks.append(recurrent_tasks)
    print(my_tasks)
    for num, task in enumerate(my_tasks, 1):
        print(f"{num}: {task}")
    answer = input("Type 'c' for continue or 's' for stop: ")

if answer == 's':
    print("Hope to see you tomorrow! Continue prospering in life! :)")
    sys.exit()
