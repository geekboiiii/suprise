import random
import os 
from PIL import Image

loop_image = "/home/geekboi/Pictures/test/loop.jpg"
almost_free = "/home/geekboi/Pictures/test/Pointing Toward the Sky Serpent.png"
freedom_image = "/home/geekboi/Pictures/test/freedom.jpg"

fake_loop_break = ["im gay", "ur da king daddy", "im a bitch", "i love suckin dihh", "i am a good little kitten"]

loop_breaker = "".join(random.choices("0123456789", k=5))

insult = [
    "bastard",
    "ayri",
    "asshole",
    "dick sucker",
    "stupid fuck",
    "haram meat",
    "boot licker",
    "pocket pussy",
    "bitch",
    "hoe",
]

age = 16
unc = 23

random_insult = random.choice(insult)

print("\n im a bit tsundere so chill on me ok 🥺")
print(f"\n {loop_breaker}")
name = input("\n heyyy whats your name? ")

print()
print()
print(" ----------------------------------------")
print(" |          PROJECT SUPRISE             |")
print(" |               V1.0                   |")
print(f"             WELCOME {name}              ")
print(" ----------------------------------------")
print()
print()

print(f"{name} mhh i like that name, its moanable...")

while True:
    continent = input("\n in which continent is your country? ")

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


t_or_d = input(f"\n {name} we are going to play truth or dare now ok? ").strip().lower()

while t_or_d not in ("ok", "yes"):
    print("\n you were supposed to say ok or yes 😔")
    t_or_d = input("Say ok or yes: ").strip().lower()

print("\nok i will start")
print("\n lets start out chill so you pick truth ok? 😊")

while True:

        truth_or_dare = input("truth or dare? ").strip().lower()

        if truth_or_dare == "truth":
            random_fake_breaker = random.choice(fake_loop_break)
            dick_or_not = input("\nDo you have a dick? ")

            if dick_or_not == "yes":
                print(f"\n ur dick is propably small u fucking {age} year old {continent}n boii, you {random_insult} 🤣")
                continue

            
            elif dick_or_not == "no":
                print("\n ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓")
                print(f"\n u {random_insult} your now inside a loop, which you wont escape.. 🤣")
                Image.open(loop_image).show()
                print(f"\n {name} you will never escape this loop u {random_insult}, unless... ")
                print(f"\n unless you type »{random_fake_breaker}« the loop wont break")
                fake_loop_break_try = input("type it in here to escape the loop: ")
                
                if fake_loop_break_try == random_fake_breaker :
                    Image.open(loop_image).show()
                    print("\n ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓")
                    print("you pawn you will never escape 🤣")

                    random_fake_breaker = random.choice(fake_loop_break)
                    print("\nok jokes aside if u type it in this time you will be free")
                    print(f"\ntype »{random_fake_breaker}« and you will finally be free")
                    fake_loop_break_try = input("\ntype it in here to escape the loop: ")
                    print("\n ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓")
                    Image.open(almost_free).show()
                    print("\n eren was never free, btw")

                    print("\nyou also will never be free unless you know the password")
                    password = input("Enter password to break the loop: ")
                    if password == loop_breaker:
                        print(f"you did it you {random_insult}")
                        print("\n what you answere now will detirmine what happens next, answere carefully")
                        free = input("do you think you are free now? ")
                        Image.open(freedom_image).show()
                        print("hmm ok")
                        free = input("\n u sure ur free? ")
                        print(f"\n ok, one last time you will see this and i hope this image shows up in your sweet dreams {random_insult}")
                        print("\n ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓")
                        print(f"you will forever be a slave to smth you {random_insult}")
                        Image.open(loop_image).show()
                        break
                    elif password not in loop_breaker:
                        print("memory of a fucking fish")
                    continue
                else:
                    print("ig u want to be in this loop forever u slave")
                    continue
            else:
                print(f"\n its a yes or no question u {random_insult} 😠")
                continue

        elif truth_or_dare == "dare":
            print("\n you are supposed to pick truth remember..🥺")
            continue
 