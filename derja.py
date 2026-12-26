"""A small Tunisian Arabizi phrase guide for the local Jarvis interface."""
import re
import unicodedata

PHRASES = [
    (r"(?:chneya|chnowa|chniya|chnoua)\s+(?:ta3ref|taaref|ta3raf)\s+(?:3la|3al|ala)", "Que sais-tu sur"),
    (r"(?:fin|win)\s+(?:nal9a|nel9a)", "Où est-ce que je trouve"),
    (r"(?:kifech|kifach|kifesh)\s+(?:na3mel|naamel|n3amel)", "Comment faire"),
    (r"(?:tnajem|tnajjem|tnajm|tnajemch)", "tu peux"),
    (r"(?:najem|najjem|najm)", "je peux"),
    (r"(?:ma\s*fhemtch|mafhemtch|mafhmtch)", "je n’ai pas compris"),
    (r"(?:chbih|chbiha|habech|habesch)", "qu’est-ce qui ne va pas"),
    (r"(?:chneya|chnowa|chniya|chnoua)", "quoi"),
    (r"(?:kifech|kifach|kifesh)", "comment"),
    (r"(?:na9ra|ne9ra|n9ra)", "j’étudie"),
    (r"(?:tawjih|tawjeh)", "orientation"),
    (r"(?:nheb|n7eb|n7ebb)", "je veux"),
    (r"(?:ou|w)\s+(?:zida|zeda)", "et aussi"),
    (r"(?:bederja|bedarja|beddarja|bederga)", "en dialecte tunisien"),
    (r"(?:ma3neha|maaneha)", "cela signifie"),
    (r"(?:شنوة|شنية|شنوّة)", "quoi"),
    (r"(?:كيفاش)", "comment"),
    (r"(?:نقرا|نقراو)", "j’étudie"),
    (r"(?:بالدارجة|بالدّارجة)", "en dialecte tunisien"),
]

PERSON = re.compile(
    r"(?:chneya|chnowa|chniya|chnoua)\s+(?:ta3ref|taaref|ta3raf)\s+(?:3la|3al|ala)\s+(.+)"
    r"|(?:شنوة|شنية|شنوّة)\s+تعرف\s+على\s+(.+)", re.I)


def plain(text):
    return unicodedata.normalize("NFKC", text).strip()


def person_query(text):
    match = PERSON.search(plain(text))
    if not match:
        return None
    name = next(g for g in match.groups() if g).strip(" ?!.,،؟")
    return name[:80] or None


def gloss(text):
    text = plain(text).lower()
    parts = []
    for pattern, meaning in PHRASES:
        regex = rf"(?<!\w)(?:{pattern})(?!\w)"
        if re.search(regex, text, re.I):
            parts.append(meaning)
    return list(dict.fromkeys(parts))


def arabizi(text):
    return bool(re.search(
        r"\b(chneya|chnowa|chniya|kifech|ta3ref|3la|na3mel|na9ra|"
        r"nheb|tnajem|bederja|famech|chbih|nal9a|tal9a|5ater|5tare|ena|em3ak|"
        r"behi|nahki|tefhemni|yefhem|fhemet|mafhemnich|belegde|bel5alet|a3tih)\b",
        text, re.I))


def search_terms(text):
    words = set(re.findall(r"[^\W_]{4,}", plain(text).lower()))
    stop = {"chneya", "chnowa", "chniya", "kifech", "kifach", "ta3ref",
            "bederja", "tounsia", "ma3neha", "em3ak", "enti", "behi",
            "dans", "avec", "pour", "quels", "quelle", "quelles", "moi",
            "quoi", "cela", "comment", "sais", "sur", "que", "est",
            "trouve", "trouver", "faire", "peux", "dans", "avec", "pour"}
    words.difference_update(stop)
    for term in gloss(text):
        words.update(w for w in re.findall(r"[^\W_]{4,}", term.lower())
                     if w not in stop)
    return words


# Normalize common Tunisian Latin spellings before sending a question to the
# local model. Keep names and French/English technical terms unchanged.
LEXICON = {
    "chneya": "quoi", "chnowa": "quoi", "chniya": "quoi", "chnoua": "quoi",
    "kifech": "comment", "kifach": "comment", "kifesh": "comment",
    "fin": "où", "win": "où", "nal9a": "je trouve", "nel9a": "je trouve",
    "na3mel": "faire", "n3amel": "faire", "naamel": "faire",
    "na9ra": "j’étudie", "ne9ra": "j’étudie", "n9ra": "j’étudie",
    "tawjih": "orientation", "tawjeh": "orientation", "ena": "moi",
    "ye5i": "donc", "5ater": "parce que", "nheb": "je veux", "n7eb": "je veux",
    "tnajem": "tu peux", "tnajjem": "tu peux", "najem": "je peux",
    "ta3ref": "tu sais", "taaref": "tu sais", "3la": "sur", "3al": "sur le",
    "ma3neha": "cela signifie", "fi": "dans", "fel": "dans le",
    "m3aya": "avec moi", "em3aya": "avec moi", "em3ah": "avec lui",
    "em3ak": "avec toi", "bederja": "en dialecte tunisien",
    "tounsia": "tunisien", "behi": "bien", "haja": "chose",
    "hethi": "ceci", "hetha": "ceci", "hatha": "ceci", "houni": "ici",
    "mafhmtch": "je n’ai pas compris", "mafhemtch": "je n’ai pas compris",
    "famech": "est-ce qu’il y a", "fama": "il y a",
    "zeyed": "de plus", "zeda": "aussi", "zida": "aussi",
    "rodou": "rends-le", "etrodou": "rends-le", "yefhemni": "il me comprend",
    "yefhem": "il comprend", "nahki": "je parle", "nahkilou": "je lui parle",
    "mouch": "pas", "moch": "pas", "alech": "pourquoi", "3lech": "pourquoi",
    "tawa": "maintenant", "klem": "paroles", "belhi": "s’il te plaît",
    "nenzel": "je clique", "nenzelch": "je clique",
    "mezelet": "toujours", "mazelt": "encore", "mahich": "elle n’est pas",
    "behya": "bien", "behih": "bien", "belegde": "vraiment", "belgde": "vraiment",
    "tefhemech": "tu ne comprends pas", "yefhemni": "il me comprend",
    "tefhemni": "tu me comprends", "esta3mel": "utilise",
    "ki": "quand", "haka": "comme ça", "howa": "lui",
    "ken": "si", "etnajel": "tu peux", "tnajmch": "tu ne peux pas",
    "jawibni": "réponds-moi", "jewbni": "réponds-moi",
    "kifech": "comment", "kifeh": "comment", "chnowa": "quoi",
    "chnoua": "quoi", "win": "où", "finn": "où", "najemch": "je ne peux pas",
    "tnajemch": "est-ce que tu peux", "na7ki": "je parle", "nahki": "je parle",
    "nahkil": "je parle à", "3andi": "j’ai", "3andek": "tu as",
    "mte3i": "mon", "mte3ek": "ton", "mta3i": "mon", "mta3ek": "ton",
    "bech": "pour", "wahda": "une", "wahed": "un", "kol": "tout",
    "elkol": "tout", "3lech": "pourquoi", "3lechh": "pourquoi",
    "nra": "je vois", "nraha": "je la vois", "nrahou": "je le vois",
    "nenzel": "je clique", "enzell": "je clique", "ensob": "j’installe",
    "nsobou": "je l’installe", "nhel": "j’ouvre", "yethal": "il s’ouvre",
    "fhemni": "comprends-moi", "fhemetni": "tu m’as compris",
}


def interpret(text):
    text = plain(text)
    if re.search(r"\b(mnin|menwin|menin|mnine|d’où|d'où)\b", text, re.I) and re.search(
            r"info|ma3loumat|m3loumet|cv|ijib|tجيب", text, re.I):
        return ("D’où viennent ces informations ?"
                + (" Je parle de mon CV." if re.search(r"\bcv\b", text, re.I) else ""))
    if not arabizi(text):
        return text
    person = person_query(text)
    if person:
        return f"Que sais-tu sur {person} ?"
    lower = text.lower()
    if re.search(r"\b(tnajem|tnajjem|tnajm|etnajel)\b", lower) and re.search(
            r"\b(tefhemni|tfhemni|yefhemni|fhemni|fahm|fahem)\b", lower):
        return "Est-ce que tu peux me comprendre quand je parle en dialecte tunisien ?"
    learn = re.search(r"\b(?:net3allem|net3alem|net3allemou|net3alem|neta3allem|net3lm)\s+(.+)", text, re.I)
    if learn and re.search(r"\b(kifech|kifach|kifesh|kifeh|kif)\b", lower):
        return f"Comment puis-je apprendre {learn.group(1).strip(' ?!.,')} ?"
    if re.search(r"\b(model|modèle|modele)\b", lower) and re.search(
            r"\b(tal9a|tel9a|nal9a|l9it)\b", lower) and re.search(
            r"\b(yefhem|yfhem|tefhem)\b", lower):
        return ("Peux-tu installer un modèle qui comprend le tunisien ?"
                + (" Permets aussi à Jarvis de rechercher sur Internet si nécessaire."
                   if re.search(r"internet|web", lower) else ""))
    if re.search(r"\b(micro|mecro|macro|microphone)\b", lower) and re.search(
            r"\b(fhem|tefhem|yefhem|fhemet|fahm|fhemni|bel5alet|bel5let)\w*", lower):
        return ("Quand j’utilise le microphone, tu comprends mal mon tunisien. "
                "Comment améliorer la compréhension de ce que je dis ?")
    text = re.sub(r"\b(?:fin|win)\s+(?:nal9a|nel9a)\b",
                  "Où est-ce que je trouve", text, flags=re.I)
    text = re.sub(r"\b(?:kifech|kifach|kifesh)\s+(?:na3mel|n3amel|naamel)\b",
                  "Comment faire", text, flags=re.I)
    text = re.sub(r"\b(?:chneya|chnowa|chniya|chnoua)\s+(\w+(?:\s+\w+){0,2})\s+ma3neha\b",
                  r"Que signifie \1", text, flags=re.I)
    normalized = re.sub(r"\b\w+\b",
                        lambda m: LEXICON.get(m.group().lower(), m.group()), text)
    if re.search(r"\b[a-z]*\d[a-z0-9]*\b", normalized, re.I):
        return f"Message original en derja tunisienne : {text}\nRepères possibles en français : {normalized}"
    return normalized
