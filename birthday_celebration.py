import time
import sys

# Function to display fireworks

def fireworks():
    print("\033[1;31m*")  # Firework pattern
    time.sleep(0.1)
    print("\033[1;33m*")  # Firework pattern
    time.sleep(0.1)
    print("\033[1;32m*")  # Firework pattern

# Function to display birthday cake

def cake():
    print("\n\033[1;33m       i i i       ")
    print("       | | |       ")
    print("     __|_|_|__     ")
    print("    |~~~~~~~~~|    ")
    print("    |  HAPPY  |    ")
    print("    | BIRTHDAY|    ")
    print("    |~~~~~~~~~|    ")
    print("~~~~~~~~~~~~~~~~~~~")

# Display greeting

def main():
    print("Happy Birthday! 🎉")
    print("Let’s celebrate with fireworks!")
    for _ in range(5):  # Display fireworks 5 times
        fireworks()
    cake()  # Display cake

if __name__ == '__main__':
    main()