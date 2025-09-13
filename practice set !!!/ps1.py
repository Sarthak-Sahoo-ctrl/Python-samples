# question 1 :-
a= "Twinkle, twinkle, little star,\nhow I wonder what you are.\n Up above the world so high,\nlike a diamond in the sky.\n Twinkle, twinkle, little star,\n how I wonder what you are."
print(a)

# question2:-
table=5*1,5*2,5*3,5*4,5*5,5*6,5*7,5*8,5*9,5*10
b=f"here is the table of 5 is /n {table}"
print(b)

# question3
import pyttsx3
engine = pyttsx3.init()
engine.say("Hey I am good")
engine.runAndWait()

# question4
import os

def print_files_only(path='.'):
    try:
        print(f"Files in '{path}':")
        for entry in os.listdir(path):
            full = os.path.join(path, entry)
            if os.path.isfile(full):
                print(entry)
    except Exception as e:
        print(f"Error: {e}")





