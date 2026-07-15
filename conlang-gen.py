import random
import ast

# make the base of things
def gen_rules(prompt, default_one, default_two): #19 lines
    """
    generates the rules for min - max questions

    para:
    prompt - string - what is being changed?
    default_one - int - what is the default minimum?
    default_two - int - what is the default maximum?
    """    
    # makes a rule list ex:["y", 1, 1] for the rule list using min and max
    change_rules = input(f"\nchange {prompt}? (default: {default_one} - {default_two}, y/n): ").lower()
    if change_rules == "y":
        min_rule = int(input(f"Min {prompt}: "))
        max_rule = int(input(f"Max {prompt}: "))
        rules_list = ["y", min_rule, max_rule]
    else:
        # should output "n"
        rules_list = ["y", default_one, default_two]
    return rules_list

def gen_list(prompt): #16 lines
    """
    makes a list of inputed sounds, one at a time

    para: prompt - string - the prompt to know what is being asked
    """
    list = []
    asking = True
    print(prompt)
    while asking == True:
        sound = input("Enter sound: ")
        if sound == "---":
            asking = False
        else:
            list.append(sound)
    return list

def get_info(): #103 lines
    """
    gets information from user, what the rules are, if they want to do default, and connects to asking for the sounds.
    """
    # ask if have a copy paste from this program
    file_info = input("Do you have the copy-paste full file from this program? (includes rules and phonetics) (y/n) ").lower()
    if file_info == "y":
        # paste file info
        print("Paste full file:")
        file_string = input("> ")
        # i was told to change it to ast.literal_eval which can take quotation marks and apostrophes together.
        rule_list = ast.literal_eval(file_string)
    # asks for default rules
    else:
        change_rules = input(f"\nchange rules? (default: word length: 1-4 syl, syl size: v - cv'c, y/n): ").lower()

        # default values
        len_min, len_max = 1, 4
        ic_min,   ic_max = 0, 1
        v_min,     v_max = 1, 1
        fi_min,   fi_max = 0, 1
        t_min,     t_max = 0, 1

        if change_rules == "y":
            # the length of the word min and max rules
            len_rules = gen_rules("number of syllables per word", len_min, len_max)

            # the syllable cvc+ rules
            in_con_rules = gen_rules("number of initial consanants per syllable", ic_min, ic_max)
            v_rules      = gen_rules("number of vowels per syllable"            ,  v_min,  v_max)
            fi_con_rules = gen_rules("number of final consanants per syllable"  , fi_min, fi_max)
            tone_rules   = gen_rules("number of tones per vowel"                ,  t_min,  t_max)
            # all syl_rules list

            change_except = input(f"\nchange exceptions? (default: none, y/n): ").lower()
            if change_except == "y":
                change_exclude = input(f"\nchange exclusions? (default: none, y/n): ").lower()
                if change_exclude == "y":
                    exclude_list = gen_list('Enter sound exclusion exceptions\nType: "---" to end')
                else:
                    exclude_list = []
                change_add = input(f"\nchange additions? (default: none, y/n): ").lower()
                if change_add == "y":
                    add_list = gen_list('Enter sound addition exceptions\nType: "---" to end')
                else:
                    add_list = []
            change_syl_break = input(f"\nchange break between syllables? (default: none, y/n): ").lower()
            if change_syl_break == "y":
                syl_break = input("Enter break: ")
            else:
                syl_break = ""
            
            got_sounds = get_sounds(syl_break)
            sound_dict = got_sounds[0]
            
        # defaults
        else:
            len_rules =   ["y", len_min, len_max]

            in_con_rules =["y",  ic_min,  ic_max]
            v_rules =     ["y",   v_min,   v_max]
            fi_con_rules =["y",  fi_min,  fi_max]
            tone_rules =  ["y",   t_min,   t_max]

            add_list = []
            exclude_list = []

            got_sounds = get_sounds("")
            sound_dict = got_sounds[0]
            default = got_sounds[1]
            syl_break = got_sounds[2]

            if default in ["base", 1]:
                base_exclude = ["tta'tt"]
                exclude_list = base_exclude
            elif default in ["jap", 2]:
                jap_exclude = ["shu", "cho", "ti", "tu", "yi", "ye", "wi", "wu", "we", "sha", "she", "tsi", "tsa", "tse", "tso"]
                exclude_list = jap_exclude
            elif default in ["mer", 3]:
                mer_exclude = [
                    "wh", "wm", "wn", "hw", "mw", "nw", #mixing whistles and hums
                    "h^", "h-", "h_", "n^", "n-", "n_", "m^", "m-", "m_", #mixing hums and tones (because hums already have tones)
                    f"ii{syl_break}i", f"aa{syl_break}a", f"uu{syl_break}u", f"ww{syl_break}w", 
                    f"hh{syl_break}h", f"nn{syl_break}n", f"mm{syl_break}m", #super long vowels of the same type
                    f"i{syl_break}ii", f"a{syl_break}aa", f"u{syl_break}uu", f"w{syl_break}ww", 
                    f"h{syl_break}hh", f"n{syl_break}nn", f"m{syl_break}mm", #super long vowels of the same type
                    ] 
                exclude_list = mer_exclude
            elif default in ["zih", 4]:
                zih_exclude = []
                exclude_list = zih_exclude
            elif default in ["sim", 5]:
                sim_exclude = ["ba", "em"]
                exclude_list = sim_exclude
            else:
                exclude_list = []
            # exclude_list = mer_exclude

        syl_rules = [in_con_rules, v_rules, fi_con_rules, tone_rules, syl_break]
        except_rules = [add_list, exclude_list]

        # gets the phonetics, for the final list

        rule_list = [len_rules, syl_rules, sound_dict, except_rules]

    return rule_list

def get_sounds(syl_break): #110 lines
    """
    gets sounds from the user, whether from a file or from the user

    para: default - string
    """
    change_default = input("\nChange from default sounds? (y/n) ").lower()
    
    if change_default == "n":

        default = input("Which default? (# 1-5 or name [base, jap, mer, zih, sim]): ").lower()
        try:
            float(default)
            default = int(default)
        except ValueError:
            default = str(default)

        # these are the different default options
        if default in ["base", 1]:
            base_phons = {'t': ['c', 't'], 'a': ['v', 'a'], "'": ['t', "'"], "u": ['x', "u"]}
            syl_break = ""
            sound_dict = base_phons
        elif default in ["jap", 2]:
            jap_phons = {
                # vowels
                'a': ['v', 'a'], 'i': ['v', 'i'], 'u': ['v', 'u'], 'e': ['v', 'e'], 'o': ['v', 'o'], 
                # consonants
                'k': ['ic', 'k'], 'sh': ['ic', 'x'], 't': ['ic', 't'], 'ch': ['ic', 'c'], 'r': ['ic', 'r'], 
                'ts':['ic', 'v'], 'h': ['ic', 'h'], 'm': ['ic', 'm'], 'y': ['ic', 'y'], 'w': ['ic', 'w'], 
                # 'nn':['fc', 'N'], 
                's': ['c', 's'], 'n': ['c', 'n'], 
                # tones
                # '-': ['t', '-'], "'":['t', "'"], '_':['t', '_']
                }
            syl_break = ""
            sound_dict = jap_phons
        elif default in ["mer", 3]:
            mer_phons = {
            # vowels
            'a' : ['v', 'a'], 'i' : ['v', 'i'], 'u' : ['v', 'u'], 'w' : ['v', ''], 'h' : ['v', ''], 'm' : ['v', ''], 'n' : ['v', ''], 
            'aa': ['v', 'A'], 'ii': ['v', 'I'], 'uu': ['v', 'U'], 'ww': ['v', ''], 'hh': ['v', ''], 'mm': ['v', ''], 'nn': ['v', ''], 
            # clicks
            'c' : ['c', 'c'], 'd' : ['c', 'd'], 'k' : ['c', 'k'], 't' : ['c', 't'], 'p' : ['c', 'p'], 'q' : ['c', 'q'], 'g' : ['c', 'g'],
            'cc': ['i', 'x'], 'dd': ['i', 'b'], 'kk': ['i', 'X'], 'tt': ['i', 'r'], 'pp': ['i', 'B'], 'qq': ['i', 'V'], 
            "c'": ['i', 'C'], "d'": ['i', 'D'], "k'": ['i', 'K'], "t'": ['i', 'T'], "p'": ['i', 'P'], "q'": ['i', 'Q'], "g'": ['i', 'G'], 
            # sounds
            'ch': ['c', 'J'], 'l' : ['c', 'l'], 'ss': ['c', 'z'], 
            'ts': ['i', 'v'], 'll': ['i', 'L'],'sss': ['c', 'Z'], 
            's' : ['c', 's'], 'rr': ['i', 'R'], "s'": ['i', 'S'], 
            # tones
            '^': ['t', '^'], '-': ['t', '-'], '_': ['t', '_'], 
            '^-': ['t', '`'], '^_': ['t', '`'], '-_': ['t', ':'], 
            '-^': ['t', '"'], '_^': ['t', ';'], '_-': ['t', '~']}
            syl_break = "."
            sound_dict = mer_phons
        elif default in ["zih", 4]:
            zih_phons = {
                # consanants
                'r':  ['c', 'r'], 'f':  ['c', 'f'], 'j':  ['c', 'j'], 'h':  ['c', 'h'], 'l':  ['c', 'l'], 'm':  ['c', 'm'],
                'n':  ['c', 'n'], 'p':  ['c', 'p'], 's':  ['c', 's'], 'w':  ['c', 'w'], 'th': ['c', 'q'], 'sh': ['c', 'x'], 
                'v':  ['c', 'v'], 'rr': ['c', 'R'], 'y':  ['c', 'y'], 'jh': ['c', 'J'], 'g':  ['c', 'g'], 'd':  ['c', 'd'], 
                'b':  ['c', 'b'], 't':  ['c', 't'], 'k':  ['c', 'k'], 'z':  ['c', 'z'], 'ch': ['c', 'X'], 'thh':['c', 'Q'],
                # vowels
                'ai': ['v', 'A'], 'ee': ['v', 'e'], 'ie': ['v', 'i'], 'oh': ['v', 'O'], 'oo': ['v', 'c'], 'uh': ['v', 'u'], 
                'a':  ['v', 'a'], 'eh': ['v', 'E'], 'ih': ['v', 'I'], "o'": ['v', 'o'], 'oi': ['v', 'Y'], 'uh': ['v', 'u']
                #no tones
                }
            syl_break = "-"
            sound_dict = zih_phons
        elif default in ["sim", 5]:
            sim_phons = {
                't': ['c', 't'], 'd': ['c', 'd'],
                'b': ['ic', 'b'], 'c': ['ic', 'c'],
                'a': ['v', 'a'], 'e': ['v', 'e'], 'o': ['v', 'o'],
                'l': ['fc', 'l'], 'm': ['fc', 'm'],
                "'": ['t', "'"], '_': ['t', '_']
            }
            syl_break = '-'
            sound_dict = sim_phons
        else:
            base_phons = {'t': ['c', 't'], 'a': ['v', 'a'], "'": ['t', "'"], "u": ['x', "u"]}
            syl_break = ""
            sound_dict = base_phons
            # '': ['', ''], 
    
    # ask for file
    else:
        default = 0
        syl_break = ""
        have_file = input("\nDo you have a phonetic file (from this program?) (y/n) ").lower()
        if have_file == "y":
            # if there is a file, this is where you put it
            print("Paste phonetic file:")
            file_string = input("> ")
            sound_dict = ast.literal_eval(file_string)

        # goes through and asks for information on each sound
        else:
            asking = True
            # the sound
            print("\nplease input a sound, \nthen kind (consanant, vowel or tone), \nthen symbol, \n" \
            # ending
            "type '---' when done\n"
            "format: thh c T\n")

            sound_dict = {}
            # actually getting the sound from the user.
            while asking == True:
                sound = input("\nEnter sound: ")
                if sound == "---":
                    asking = False
                else:
                    kind = input("Enter kind: ")
                    symbol = input("Enter symbol: ")
                    # putting it in the dictionary
                    sound_dict[sound] = [kind, symbol]
                    # format: {sound: [kind, symbol]}
            print()

    return [sound_dict, default, syl_break]

# generate the length of words and syllables
def gen_len(min_len, max_len): #18 lines
    """
    makes a list of possible optional lengths from minimum an maximum values

    para:
    min_len - int - minimum value for the list
    max_len - int - maximum value for the list
    """
    len_list = []
    if (min_len - max_len) == 0:
        len_list.append(min_len)
    else:
        i = 0
        for i in range(min_len, max_len+1):
            x = i
            len_list.append(x)

    return len_list

def gen_word_len(rule_list): #19 lines
    """
    generates the length of the word as an int number

    para: rule_list - list - a big list with other lists and dictionaries inside to tell the program what to do
    """
    # ges info from rule_list
    len_rules = rule_list[0]
    min_len = len_rules[1]
    max_len = len_rules[2]

    # makes a list with the optional lengths in len_list
    len_list = gen_len(min_len, max_len)
    # print(f"word_len_list:{len_list}")

    # chooses an option from the len_list
    word_len = random.choice(len_list)

    return word_len

def gen_kind_len(rules): #11 lines
    """
    chooses the length of kind (ic/v/fc/tone etc)

    para: rules - list - the rules for the kind ["y/n", "min", "max"]
    """
    min = rules[1]
    max = rules[2]
    len_list = gen_len(min, max)
    len = random.choice(len_list)
    return len

def gen_syl_len(rule_list): #17 lines
    """
    makes an integer list to be used when making a single word for syllable lengths

    para: rule_list - list - a big list with other lists and dictionaries inside to tell the program what to do
    """
    syl_rules = rule_list[1]

    ic_len = gen_kind_len(syl_rules[0])
    v_len = gen_kind_len(syl_rules[1])
    fc_len = gen_kind_len(syl_rules[2])
    tone_len = gen_kind_len(syl_rules[3])

    # print(f"ic:{ic_len_list}(12) v:{v_len_list}(01) fc:{fc_len_list}(0123) tone:{tone_len_list}(234)")
    syl_len_list = [ic_len, v_len, fc_len, tone_len]
    return syl_len_list
    ...

# making the words and syllables themselves from sounds
def gen_word(rule_list, word_len, sound_map): #31 lines
    """
    generates a word from the sounds given, the word length given, and the syllable style given

    para:
    rule_list - list - a big list with other lists inside of it to dictate the functions of the program
    word_len - int - the number of syllables a word has
    syl_len_list - the number of sounds the initial and final conanats are, and the number of vowels and tones per syllable
    """

    word = ""
    syl_rules = rule_list[1]
    syl_break = syl_rules[4]
    # print(sound_map)

    for i in range(word_len):
        # gets the style and length of a syllable.
        syl_len_list = gen_syl_len(rule_list)
        # print(f"syl_len_list {syl_len_list}")

        # generates a syllable
        syllable = gen_syl(sound_map, syl_len_list)
        # puts it on the word with a syl_break symbol
        word = word + syllable + syl_break

    # takes off the last syl_break symbol, if there is one
    if syl_break != "":
        n = len(syl_break)
        word = word[:-n]
        
    return word

def gen_sound_map(sound_dict): #41 lines
    """
    creates a better used sound map to search by vowels or consanats etc instead of finagling with the indexing

    para: sound_dict - dict - dictionary of sounds connected to kinds and symbols. 
    (sounds are phonetic spelling, kinds are vowels or consanats etc, and symbols are single key representations of sounds)
    """

    ic_list = []
    v_list = []
    fc_list = []
    t_list = []
    ext_list = []

    for sound, value_list in sound_dict.items():
        kind = value_list[0]
        symbol = value_list[1]

        if kind == "c":
            ic_list.append(sound)
            fc_list.append(sound)
        elif kind == "ic" or kind == "i":
            ic_list.append(sound)
        elif kind == "fc" or kind == "f":
            fc_list.append(sound)
        elif kind == "v":
            v_list.append(sound)
        elif kind == "t":
            t_list.append(sound)
        else:
            ext_list.append(sound)

    sound_map  = {
        "ic": ic_list,
        "v": v_list,
        "fc": fc_list,
        "t": t_list,
        "ext": ext_list
    }

    return sound_map

def gen_syl(sound_map, syl_len_list): #28 lines
    """
    generates a single syllable from the sounds and lengths given
    para:
    sound_map - dict - keys are kinds, values are a list of possible sounds
    syl_len_list - list - the length of certain kinds in a syllable
    """

    ic = syl_len_list[0]
    v  = syl_len_list[1]
    fc = syl_len_list[2]
    t  = syl_len_list[3]
    all_ic = sound_map["ic"]
    all_v  = sound_map["v"]
    all_fc = sound_map["fc"]
    all_t  = sound_map["t"]

    syl = ""
    i_con = get_syl_sound(all_ic, ic)
    syl += i_con
    vowel = get_syl_sound(all_v, v)
    syl += vowel
    tone = get_syl_sound(all_t, t)
    syl += tone
    f_con = get_syl_sound(all_fc, fc)
    syl += f_con
    
    return syl

def get_syl_sound(all_list, kind_len): #19 lines
    """
    gets the sound for the section of a syllable, and checks that it can actually collect sounds

    para:
    all_list - list - a list of all the sounds that could be chosen from
    kind_len - int - the number of sounds to choose
    """
    # print("in get_syl_sound")
    sounds = ""
    if len(all_list) == 0:
        # print("in the if")
        kind_len = 0
    for i in range(kind_len):
        # print("in the for loop")
        sound = random.choice(all_list)
        sounds += sound
    # print(f"end of get_syl_sound: {sound}")
    return sounds

# run the program
def main(): #50 lines

    # rules and sounds
    rule_list = get_info()

    sound_dict = rule_list[2]
    sound_map = gen_sound_map(sound_dict)
    ext_list = sound_map["ext"]

    except_rules = rule_list[3]
    exclude_list = except_rules[1]

    bad_list = []
    # continues generating words until 0
    generating = True
    while generating == True:

        number_words = int(input("\nHow many words to generate? (0 to end) "))
        print()
        
        # stops generating words
        if number_words == 0:
            generating = False

        for i in range(number_words):
            # keeps going until it hits a break
            while True:
            # gets length of a word 
                word_len = gen_word_len(rule_list)
                

                # creates the word
                word= gen_word(rule_list, word_len, sound_map)

                # looks for a word that don't work with the exclusions
                bad_word = False
                for sound in exclude_list:
                    if sound in word:
                        bad_list.append(word)
                        bad_word = True
                        break
                
                # checks for a word that don't follow the letter length
                letter_len = len(word)
                # if letter_len < min_letter or letter_len > max_letter:
                #         bad_list.append(word)
                #         bad_word = True
                #         break
                
                # prints the word if it works
                if bad_word == False:
                        print(word)
                        break

    print(f"\ncopy-paste full file (includes phonetic file): \n{rule_list}\n")
    print(f"\ncopy-paste only phonetic file (discludes rules): \n{sound_dict}\n")

    if len(bad_list) != 0:
        print(f"\nlist of rejected words: \n{bad_list}\n")
    if len(ext_list) != 0:
        print(f"\nbroken: \n{ext_list}\n")
    ...

if __name__ == "__main__":
    print()
    main()
    print()

""" for testing, copy below and paste it (uses all defaults)
n
n
n
1
5
0

"""
""" for testing, (adding basic sounds and tones, ta')
n
y
y
1
5
y
0
2
y
1
2
y
0
2
n
y
y
ttaa'tt
---
n
y
-
y
n
t
c
t
a
v
a
'
t
'
---
5
0

"""
"""

"""