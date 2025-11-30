#hello, this is the start of the new project/quiz
#This is a MadLibs project 
#My name: Zephan Moua
#Who I collaborated with: N/A

print('''************************************
|                                  |
|      Welcome to MadLibs          | 
|                                  |
************************************''')

(''''MadLibs is a fill-in-the-blanks story
game. The player must choose words based on the 
given prompts, and the computer will return a 
short story that includes the words the user chose.''')

play = input("Do you want to play MadLibs?(y/n) ")

if play == "y":
    person_name = input("Choose a name for a person: ")
    place = input("Choose a place: ")
    noun_1 = input("Choose a singlular noun: ")
    animal_1 = input("Choose an animal: ")
    adjective_1 = input("Choose an adjective for a feeling: ")
    adjective_2 = input("Choose an adjective: ")
    adjective_3 = input("Choose an adjective: ")
    animal_2 = input("Choose an animal: ")
    food = input("Choose a food: ")
    
    print("""
    Over break I am going camping with """ +person_name+""". It is important 
    to be prepared when camping at place , so I made sure to pack a 
    sleeping bag, flashlight, and a """ +noun_1+""". The possibility of seeing a 
    """ +animal_1+""" makes me feel """ +adjective_1+""". I am excited to go 
    hiking on the """ +adjective_2+""" trail. If I see a """ +adjective_3 +""" """ +animal_2+"""
    on the hike, I will take it home as my new pet! The best part of 
    camping is eating """ +food+""" by the campfire!
    """)
    
    print("Thanks for playing! Goodbye!")
    
else:
    print("Goodbye!")
    
    
print("This is the second part of the quiz.")
#Hello
#My name is Zephan
#People I worked with: N/A


answer = input("Would you like an addition or subtraction problem?")

if answer == "addition":
    a_number_1 = float(input("What do you want your first number to be? "))
    a_number_2 = float(input("what do you want your second number to be? "))
    answer = print("This is the answer to your addition problem:", (a_number_1 + a_number_2))

else:
    s_number_1 = float(input("What do you want your first number to be? "))
    s_number_2 = float(input("what do you want your second number to be? "))
    answer = print("This is the answer to your subtraction problem:", (s_number_1 - s_number_2))


print("Thank you for testing my code!")
