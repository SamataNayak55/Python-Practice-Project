import random 

subjects = [
    " narendra modi ",
    " niramala sitaraman",
    "DBoss",
    "Sidharamayya",
    "Ranganna",
    "ipl",
    "pakisthan",
    "world war",
    "trump",
    
]

actions = [
    "launchess",
    "laughs",
    "cries",
    "dances",
    "sings",
    "runs",
    "loves",
    "follows",
    " compliments",
    "attacks",

]

place_or_thing =[
    "At gutter",
    "in toilet",
    "in aeroplane",
    "at wadrob",
    "during dance class",
    "on mount everest",
    "inside drawer",
    "inside cooker",
    "during parliment assembly",
    "in the media",
    "in instagram reels",
    
]
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_things = random.choice(place_or_thing)
    print("BREAKING NEWS : /n")
    print( subject,action,place_or_things)
    
    user_input = input("Do you want more!!?? (yes/no)".strip().lower())
    if user_input == "no":
        break
    
print("\n Thanks for using the fake news headline enerator .. have a fun day!!!!")