print()

import random

soundlist = {
    "mer": {
        "ic": ["c.", "c'.", "cc.", "ch.", "d.", "d'.", "dd.", "k.", "k'.", "kk.", "l.", "l'.", "ll.", "m.", "mm.", "n.", "nn.", "p.", "p'.", "pp.", "rr.", "s.", "s's.", "ss.", "sss.", "t.", "t'.", "tt.", "ts."],
        "fc": ["c.", "c'.", "cc.", "ch.", "d.", "d'.", "dd.", "k.", "k'.", "kk.", "l.", "l'.", "ll.", "m.", "mm.", "n.", "nn.", "p.", "p'.", "pp.", "rr.", "s.", "s's.", "ss.", "sss.", "t.", "t'.", "tt.", "ts."],
        "v": ["a", "i", "u", "w",],
        "+": [".", ".", ".", "_.", "=.", "^."]
    },
}

syllist = ["v+", "v+v+",
           "v+c", "v+v+c",
           "v+cc", "v+v+cc",
           "v+ccc", "v+v+ccc",

           "iv+", "iv+v+",
           "iv+c", "iv+v+c",
           "iv+cc", "iv+v+cc",
           #"iv+ccc", "iv+v+ccc",

           "iiv+", "iiv+v+",
           "iiv+c", "iiv+v+c", 
           #"iiv+cc", "iiv+v+cc",
           #"iiv+ccc", "iiv+v+ccc",

           "iiiv+", "iiiv+v+",
           #"iiiv+c", "iiiv+v+c", 
           #"iiiv+cc", "iiiv+v+cc",
           #"iiiv+ccc", "iiiv+v+ccc",
           #"cv+c", "cv+", "cv+c", "cv+", "v+c"

           "v+", "v+v+", "v+c", "v+v+c", "v+", "v+v+", "v+c", "v+v+c",
           "iv+", "iv+v+", "iv+c", "iv+v+c",  "iv+", "iv+v+","iv+c", "iv+v+c", "iv+", "iv+", 
           ]

wordlist = ["s",
            "s-s",
            #"s-s-s", 
            #"s-s-s-s", 
            "s", "s", "s-s", "s-s", "s-s", "s-s-s"
            ]

language = "mer"

def gensoundword():
    wordtosyl = ""
    for syl in random.choice(wordlist):
        if syl == "s":
            wordtosyl += random.choice(syllist)
        elif syl == "-":
            wordtosyl += "-"

    letters = ""
    for num, char in enumerate(wordtosyl):
        if char == "i":
            letters += random.choice(soundlist[language]["ic"])
        elif char == "c":
            letters += random.choice(soundlist[language]["fc"])
        elif char == "v":
            letters += random.choice(soundlist[language]["v"])
        elif char == "+":
            letters += random.choice(soundlist[language]["+"])
        elif char == "-":
            letters += "-"
        

    #print(":", wordtosyl)
    return letters

def main():
    gen = True
    # Word generation input
    while gen == True:
        
        print()
        words = input("how many words to generate? (--- to end)")
        print()

        if words == "---":
            gen = False
            print("Program ended")

        elif words.isnumeric() == False:
            print("Please enter valid number.")
            print()

        else:
            for _ in range(int(words)):
                newword = ""
                newword = gensoundword()
                print(newword)
                #print("-")
                #print () 

if __name__ == "__main__":
    print()
    main()
    print()