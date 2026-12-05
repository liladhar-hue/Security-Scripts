import subprocess
import os

#creating a simple function which help to execute commands in a loop 
def shell():
    while True:
        command = input("myshell> :", ).strip()

        if command == 'exit':
            print("Exiting the shell....")
            break
        elif command == 'pwd':
            print(os.getcwd())
        elif command.startswith("cd"):
            try :
                os.chdir(command[3:])
            except OSError as e:
                print(e)
        elif command == '':
            continue
        else:
            try:
                result = subprocess.run(command, shell=True, capture_output=True, text=True)
                print(result.stdout, end="")
                print(result.stderr, end="")
            except Error as e:
                print("Error:", e)

shell()
