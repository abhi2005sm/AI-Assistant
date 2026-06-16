import os
from random import randint
import time

pas = input ("send the passwprd:")
keys=[
    "1","2","3","4","5","6","7","8","9","0",
    "a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"
]
pwg ="" 
attempts =0
start_time =time.time()

while pwg !=pas:
    pwg = "" 
    attempts +=1
    for i in range(len(pas)):
        guessPass = keys[randint(0,4)]
        pwg = str(guessPass)+ str(pwg)
        print(pwg)
        print("attacking ....please wait!")
        os.system("cls") 
end_time =time.time()
total_time =end_time -start_time
print(f"The pass is : {pwg}")
print(f"Total Attempts:{attempts}")
print(f"Time taken:{total_time:.2f} seconds")