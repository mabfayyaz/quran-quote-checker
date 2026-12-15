import re

STOP = set("""
a an the and or but if of to in on at for with by from as into upon about
is are was were be been being am will shall would should may might can could
do does did has have had not no nor so then than that this these those there here
it its he him his she her they them their we us our you your i me my
himself herself itself themselves yourselves ourselves
who whom whose which what whoever when where all every each any some
indeed verily truly surely say said
""".split())

SAME = {"god": "allah", "lord": "allah"}

def key_words(text):

    words = re.findall(r"[a-z]+", text.lower())
    return {SAME.get(w,w)[:4] for w in words if w not in STOP and len(w) > 2}

def coverage(quote, verse):

    q = key_words(quote)
    if not q:
        return 1.0
    return len(q & key_words(verse)) / len(q)

if __name__ == "__main__":
    verse = ("And those you call upon besides Him are unable to help you, "
             "nor can they help themselves.")
    print(key_words("God helps those who help themselves."))
    print(coverage("God helps those who help themselves.", verse))