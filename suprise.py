import random
import os 
from PIL import Image

loop_image = "/home/geekboi/Pictures/test/loop.jpg"
freedom_image = "/home/geekboi/Pictures/test/freedom.jpg"

fake_loop_break = ["im gay", "ur da king daddy", "im a bitch", "i love suckin dihh, i am a good little kitten"]

loop_breaker = "".join(random.choices("0123456789", k=5))

insult = [
    "bastard",
    "ayri",
    "asshole",
    "dick sucker",
    "stupid fuck",
    "haram meat",
    "boot licker",
    "pocket pussy"
    "bitch"
    "hoe"
]

random_insult = random.choice(insult)

age = 16
unc = 24

print("\n im a bit tsundere so chill on me ok 🥺")
print(f"\n remember {loop_breaker}")
name = input("\n heyyy whats your name? ")
print("\n oohh, nice name i like it🤩")

continent = input("\n in which continent is your country? ")

while True:
    if continent == "afrika":
        print("stop lying..👀")
        break

    elif continent == "amerika":
        print("on some cowboy shi")
        break

    elif continent in ("south amerika", "north amerika"):
        print("hmmm ok")
        break

    elif continent == "asia":
        print("mhhh ok, i love sushi and watch anime btw 👀")
        break
    
    elif continent == "europe":
        print("ur on some hitler or napoleon shi ig..👀")
        break

    else:
        print("honey.. u sure thats a continent? ")
        continue

user_age = int(input("\n how old are you though? "))

if user_age < age:
    print("\n ouh, a bit young wouldnt you say..? not that i dont like it..😆")

elif user_age >= unc :
    print("\n ur wayyy older than me...😅 but i dont mind...😛")

elif user_age >= age :
    print("\n now thats what i like young and strong..😋")

else:
    print("\n i asked for ur age, silly🤪")


t_or_d = input(f"\n {name} we are going to play truth or dare now ok? ")

while True:
    if t_or_d == "ok" or "yes" or "Yes" or "Ok":
        print("\nok i will start")
   
    elif t_or_d != "ok" or "yes" or "Yes" or "Ok":
        print("\n you were supposed to say ok or yes 😔")
        continue

    #else:    
        #print("\n you were supposed to say ok or yes 😔")
        #continue

        print("\n lets start out chill so you pick truth ok? 😊")

   
        
        truth_or_dare = input("truth or dare? ").strip().lower()
    while True:

        if truth_or_dare == "truth":
            random_fake_breaker = random.choice(fake_loop_break)
            dick_or_not = input("\nDo you have a dick? ")

            if dick_or_not == "yes" or loop_breaker:
                print(f"\n ur dick is propably small u fucking {age} year old {continent} boii, you {random_insult} 🤣")
                continue
            elif dick_or_not == "no":
                print(f"\n u {random_insult} kys😠")
                print(f"remember the password you {random_insult}")
                continue

            elif dick_or_not == random_fake_breaker:
                print(f"\n u {random_insult} u thought u was gonna escape the loop, kys 🤣")
                Image.open(loop_image).show()
                print(f"\n you will never escape this loop u {random_insult}, unless... ")
                print(f"\n unless you type {fake_loop_break} the loop wont break")
                fake_loop_break_try = input("type it in here to escape the loop")
                if fake_loop_break_try == fake_loop_break :
                    Image.open(loop_image).show()
                    print("you pawn you will never escape 🤣")
                    print("unless you know the password?")
                    password = input("Enter password to break the loop")
                    if password == loop_breaker:
                        print(f"you did it you {random_insult}")
                        Image.open(freedom_image).show()
                        print("eren was never free, btw")
                        break
                    elif password != loop_breaker:
                        print("memory of a fucking fish")
                    continue
                else:
                    print("no")
                    continue
            else:
                print(f"\n its a yes or no question u {random_insult} 😠")
                continue

        elif truth_or_dare == "dare":
            print("\n you are supposed to pick truth remember..🥺")
            continue
 