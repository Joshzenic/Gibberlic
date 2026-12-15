#To Do:
# Greetings [*]
# Pronouns [*]
# Core Verbs [*]
# Nouns [*]
# Adjectives [*]
# Things/Objects [*]
# Numbers/Quantifying [*]
# Grammar and Conjunctions [*]

# Pretty much done, might come back and do more but rn its complete.

words = {
    "greetings": ["askimin", "askimein", "glib"],
    "identity": ["u", "biq", "fen", "fren", "ut", "uyy", "regre"],
    "others": ["rugua", "ragar", "geer", "regeer"],
    "questions": ["qugii", "qugur", "qugeb", "qugub", "qugit", "qug"],
    "verbs": ["sub", "xibain", "buqxi", "gucku", "auur", "dukur", "buqyi", "akuoo", "jebiq", "altu"],
    "elements": ["qagkeer", "qakuur", "qakar", "qakir"],
    "states": ["awkus", "kuos", "dua"],
    "places": ["gwals", "duur", "viyr", "kyf", "vukt"],
    "animals": ["vlak", "siag", "dyeevak", "valir", "vees"],
    "relationship": ["nybar", "nibar", "nobar", "nubar", "nebar", "nabar"],
    "colours": ["derande", "verande", "tirande", "irande", "vank", "quar"],
    "sizes": ["vide", "snode", "kibe", "agiyr", "quese", "quere"],
    "weight": ["guact", "kufer", "nendad"],
    "being": ["oluve", "olufe", "fiode", "vaed", "ailjus", "vibue", "donwaric"],
    "quantity": ["mewi", "ibe", "req", "regee", "diur", "duve", "gire", "acer", "wure", "bube", "reb", "nulbet", "bibe", "siah", "nelbet"],
    "negation": ["bir", "bugre"],
    "objects": ["lefe", "kuld", "ruik", "eeix", "fhar", "arek", "fela", "floeur", "keld", "gine", "olth", "agurt", "abur", "gur", "egiua"],
    "conjunctions": ["dir", "lbs", "bie", "vyr", "ie", "ter", "ai"],
    "seasons": ["lyrnb", "abyt", "abier", "oprif"],
    "celestials": ["aiyb", "nieb", "skie", "alore", "vust"],
}

words_eng = {
    "greetings": ["welcome", "salutations", "hey"],
    "identity": ["i", "you", "he", "she", "it", "we", "them"],
    "others": ["this", "that", "here", "there"],
    "questions": ["who", "what", "when", "where", "how", "why"],
    "verbs": ["to do", "to intake", "to move", "to have", "to sit", "to fly", "to run", "to sleep", "to know", "to speak"],
    "elements": ["water", "fire", "earth", "air"],
    "states": ["solid", "liquid", "gas"],
    "places": ["head of", "beneath", "behind", "beside", "inside"],
    "animals": ["ocelot", "wolf", "furball", "rabbit", "bird"],
    "relationship": ["parental", "maternal", "paternal", "fraternal", "sororal", "filial"],
    "colours": ["red", "blue", "yellow", "orange", "black", "white"],
    "sizes": ["big", "small", "long", "short", "wide", "narrow"],
    "weight": ["heavy", "light", "medium"],
    "being": ["full", "empty", "good", "bad", "wet", "dry", "tamed"],
    "quantity": ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "many", "none", "dot", "negative"],
    "negation": ["no", "not"],
    "objects": ["leaf", "tree", "stick", "rock", "chair", "stool", "grass", "flower", "seed", "house", "path", "shirt", "pants", "hat", "shoes"],
    "conjunctions": ["for", "and", "nor", "but", "or", "yet", "so"],
    "seasons": ["autumn", "summer", "winter", "spring"],
    "celestials": ["sun", "moon", "sky", "stars", "planet"],
}

def lookup_word(target, direction="glib_to_eng"):
    target = target.strip(".!?,").lower()

    for category in words:
        gib_list = words[category]
        eng_list = words_eng.get(category, [])

        if direction == "glib_to_eng":
            for idx, gib_word in enumerate(gib_list):
                if gib_word.lower() == target and idx < len(eng_list):
                    return eng_list[idx]
                else:
                    word = f"to {target}"
                    if gib_word.lower() == word and idx < len(eng_list):
                        return eng_list[idx]
        else:
            for idx, eng_word in enumerate(eng_list):
                if eng_word.lower() == target and idx < len(gib_list):
                    return gib_list[idx]
                else:
                    word = f"to {target}"
                    if eng_word.lower() == word and idx < len(gib_list):
                        return gib_list[idx]

    return None

def translate_by_index(sentence, direction="glib_to_eng"):
    output = []
    dropped_output = []
    for raw_word in sentence.split():
        Cword = raw_word.strip(".!?,")
        punct = raw_word[len(Cword):]
        found = lookup_word(Cword, direction)
        if found:
            output.append(f"{found}{punct}")
        else:
            dropped_output.append(f"{Cword}")
    return " ".join(output) + "|" + ", ".join(dropped_output) + "."

print(f"There are {sum(len(word_list) for word_list in words.values())} words total in this conlang.")
input("Press enter to read the word list...")
for idx, i in enumerate(words):
    print(f"\n{idx + 1}. {i.upper()}\n")
    
    print("\nGibberlic:")
    print(str(words[i]).replace("[", "").replace("]", "").replace("'", ""))
    print("\nEnglish:")
    print(str(words_eng[i]).replace("[", "").replace("]", "").replace("'", ""))

ask = input("Translate a sentence? [1=glib to eng, 2=eng to glib]").strip()
if ask == "1":
    print("Warning: This is a direct translation, it will be inaccurate. Take translations with a grain of salt.")
    ask = input("Enter a Glibberlic sentence: ")
    res = translate_by_index(ask, "glib_to_eng").split("|")
    print("Translated: " + res[0])
    print("Dropped words: " + res[1])
elif ask == "2":
    print("Warning: This is a direct translation, it will be inaccurate. Take translations with a grain of salt.")
    ask = input("Enter an English sentence: ")
    res = translate_by_index(ask, "eng_to_glib").split("|")
    print("Translated: " + res[0])
    print("Dropped words: " + res[1])
else:
    print("Thanks for using this program!")

input("")
