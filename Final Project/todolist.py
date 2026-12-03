#This is part two of the final project. This is a simple to-do program that has the user add, delete, view, sort, save, and clear their
#to-do list. The program saves the list to a text file, and when the program is run again, it will extract the list from the text file and allow the user to continue working with it.
#Created by David Johnson for Intro to Programming

import datetime  #this module is used to get the current date & time



fileDir = "Final Project/todolist.txt"  #name and location of txt file that the program will use
currentDate = datetime.datetime.now().strftime("%x") #learned about dates and such from https://www.w3schools.com/python/python_datetime.asp

toDo = []


def extractList():  #getting to do list from file and putting in into a list
    with open(fileDir, "r") as file:
        lines = file.readlines()
        for line in lines[1:]:
            item, necessity, added = line.strip().split(", ")
            toAdd = [item, necessity, added]
            toDo.append(toAdd)

def addItem():  #adding item to list
    item = input("Enter the item you want to add: ")
    necessity = input("Enter the necessity level, with 1 being very little, 3 being important, and 5 being urgent (1-5): ")
    toAdd = [item, necessity, currentDate]
    toDo.append(toAdd)
    print(f"'{item}' has been added to your to-do list.")

def removeItem():  #removing item from list
    item = input("Enter the item you want to remove: ")
    for i in range(len(toDo)):
        if toDo[i][0] == item:
            del toDo[i]
            print(f"'{item}' has been removed from your to-do list.")
            return
    print(f"'{item}' was not found in your to-do list.")

def viewList():  #viewing the list
    if not toDo:
        print("Your to-do list is empty.")
        return
    print("Your to-do list:")
    for i, item in enumerate(toDo):
        print(f"{i+1}. {item[0]} (Necessity: {item[1]}, Added: {item[2]})")
    go = input("Press enter to return to the menu.")

def sortByPriority():  #sorting the list by priority, with 1 being the lowest and 5 being the highest
    i = 0
    while i < len(toDo):
        j = i + 1
        while j < len(toDo):  #this is a bubble sort, I learned about these from a highschool Java class I took
            if int(toDo[i][1]) > int(toDo[j][1]):
                toDo[i], toDo[j] = toDo[j], toDo[i]
            j += 1
        i += 1

def sortByDate():  #sorting the list by date added, with the oldest items first
    i = 0
    while i < len(toDo):
        j = i + 1
        while j < len(toDo):
            if toDo[i][2] > toDo[j][2]:
                toDo[i], toDo[j] = toDo[j], toDo[i]
            j += 1
        i += 1

def saveList():  #saving the list to a text file
    with open(fileDir, "w") as file:
        file.write(f"To-Do List - {currentDate}\n")
        for item in toDo:
            file.write(f"{item[0]}, {item[1]}, {item[2]}\n")
    print("Your to-do list has been saved.")

def clearList():  #clearing the list
    toDo.clear()
    print("Your to-do list has been cleared.")

def run():  #main function that runs the program
    extractList()
    while True:
        print("\nTo-Do List Menu:")
        print("1. View to-do list")
        print("2. Add item")
        print("3. Remove item")
        print("4. Sort by priority")
        print("5. Sort by date added")
        print("6. Save and exit")
        print("7. Clear to-do list")
        choice = int(input("Enter your choice (1-7): "))
        print()
        if choice == 1:
            viewList()
        elif choice == 2:
            addItem()
        elif choice == 3:
            removeItem()
        elif choice == 4:
            sortByPriority()
            print("Your to-do list has been sorted by priority.")
        elif choice == 5:
            sortByDate()
            print("Your to-do list has been sorted by date added.")
        elif choice == 6:
            saveList()
            break
        elif choice == 7:
            clearList()
        else:
            print("Invalid choice. Please try again.")


run()

