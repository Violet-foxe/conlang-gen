print()

import random

soundlist = {
    "zih": {
        "ic": ["r", "f", "H", "j", "l", "m", "n", "p", "s", "w", "q", "x", "v", "R", "y", "J", "g", "d", "b", "t", "k", "z", "X", "Q"],
        "fc": ["r", "f", "H", "j", "l", "m", "n", "p", "s", "w", "q", "x", "v", "R", "y", "J", "g", "d", "b", "t", "k", "z", "X", "Q"],
        "v": ["A", "e", "i", "O", "c", "Y", "a", "E", "I", "o", "u", "u"],
        # "t": ["-", "'"]
        # h> H (to avoid confusion with vowels), th > q, thh > Q, sh > x, rr > R, jh > J, ch > X,
        #ai > A, ee > e, ie > i, oh > O, oo > c, oi > Y, eh > E, ih > I, uh > u
    }
}

syllist = ["cvc", 
           "cv", 
           "vc", 
           "vt", 
           "cvc", "cv", "cvc", "cv", "vc"
           ]

wordlist = ["s", 
            "s-s", 
            "s-s-s", 
            #"s-s-s-s", 
            "s", "s-s", "s", "s-s", "s-s", "s-s-s"
            ]

language = "zih"

def gensoundword():
    wordtosyl = ""
    for syl in random.choice(wordlist):
        if syl == "s":
            wordtosyl += random.choice(syllist)
        elif syl == "-":
            wordtosyl += "-"

    letters = ""
    for num, char in enumerate(wordtosyl):
        if char == "c":
            if num == 0 or wordtosyl[num - 1] == "-":
                letters += random.choice(soundlist[language]["ic"])
            else:
                letters += random.choice(soundlist[language]["fc"])
        elif char == "v":
            letters += random.choice(soundlist[language]["v"])
        elif char == "-":
            letters += "-"

    #print(":", wordtosyl)
    return letters

def genupdown():
    upword = ""
    downword = ""
    for i, char in enumerate(newword):

        #"r", "f", "h", "j", "l", "m", "n", "p", "s", "w", "q", "x", "v", "R", "y", "J", "g", "d", "b", "t", "k", "z", "X", "Q"
        #"A", "e", "i", "O", "c", "Y", "a", "E", "I", "o", "u",
        
        #th > q, thh > Q, sh > x, rr > R, jh > J, ch > X,
        #ai > A, ee > e, ie > i, oh > O, oo > c, oi > Y, eh > E, ih > I, uh > u
            
        #weird opp: h y, m g, w k, 

        if char == "r":
            upword += "r"
            downword = "rr" + downword
        elif char == "f":
            upword += "f"
            downword = "v" + downword
        elif char == "H":
            upword += "h"
            downword = "y" + downword
        elif char == "j":
            upword += "j"
            downword = "jh" + downword
        elif char == "l":
            upword += "l"
            downword = "d" + downword
        elif char == "m":
            upword += "m"
            downword = "g" + downword
        elif char == "n":
            upword += "n"
            downword = "t" + downword
        elif char == "p":
            upword += "p"
            downword = "b" + downword
        elif char == "s":
            upword += "s"
            downword = "z" + downword
        elif char == "w":
            upword += "w"
            downword = "k" + downword
        elif char == "q":
            upword += "th"
            downword = "thh" + downword
        elif char == "x":
            upword += "sh"
            downword = "ch" + downword
        elif char == "v":
            upword += "v"
            downword = "f" + downword
        elif char == "R":
            upword += "rr"
            downword = "r" + downword
        elif char == "y":
            upword += "y"
            downword = "h" + downword
        elif char == "J":
            upword += "jh"
            downword = "j" + downword
        elif char == "g":
            upword += "g"
            downword = "m" + downword
        elif char == "d":
            upword += "d"
            downword = "l" + downword
        elif char == "b":
            upword += "b"
            downword = "p" + downword
        elif char == "t":
            upword += "t"
            downword = "n" + downword
        elif char == "k":
            upword += "k"
            downword = "w" + downword
        elif char == "z":
            upword += "z"
            downword = "s" + downword
        elif char == "X":
            upword += "ch"
            downword = "sh" + downword
        elif char == "Q":
            upword += "thh"
            downword = "th" + downword
        elif char == "A":
            upword += "ai"
            downword = "a" + downword
        elif char == "e":
            upword += "ee"
            downword = "eh" + downword
        elif char == "i":
            upword += "ie"
            downword = "ih" + downword
        elif char == "O":
            upword += "oh"
            downword = "o'" + downword
        elif char == "c":
            upword += "oo"
            downword = "oi" + downword
        elif char == "Y":
            upword += "oi"
            downword = "oo" + downword
        elif char == "a":
            upword += "a"
            downword = "ai" + downword
        elif char == "E":
            upword += "eh"
            downword = "ee" + downword
        elif char == "I":
            upword += "ih"
            downword = "ie" + downword
        elif char == "o":
            upword += "o'"
            downword = "oh" + downword
        elif char == "u":
            upword += "uh"
            downword = "uh" + downword
        elif char == "-":
            upword += "-"
            downword = "-" + downword
        elif char == " ":
            upword += " "
            downword = " " + downword
        
    return upword, downword

# Word generation input
asking = True
while asking == True:
    print()
    words = input("how many words to generate? ")
    if words == "end":
        asking = False
    else:
        for _ in range(int(words)):
            newword = ""
            upword = ""
            downword = ""

            newword = gensoundword()
            #print(newword)
            #print("-")

            upword, downword = genupdown()
            print (upword)
            #print (downword)
            #print ()   

print()