# =====================================
# LEXICAL ANALYZER
# =====================================

TOKENS = {

    # SUBJEK
    "abdi":"SUBJEK",
    "urang":"SUBJEK",
    "maneh":"SUBJEK",
    "anjeun":"SUBJEK",
    "anjeunna":"SUBJEK",
    "maranehna":"SUBJEK",

    # VERB
    "tuang":"VERB",
    "dahar":"VERB",
    "nginum":"VERB",
    "maca":"VERB",
    "nulis":"VERB",
    "diajar":"VERB",
    "meuli":"VERB",
    "ngajual":"VERB",
    "ulin":"VERB",
    "mandi":"VERB",
    "saré":"VERB",
    "leumpang":"VERB",
    "lumpat":"VERB",

    # OBJEK
    "sangu":"OBJEK",
    "cai":"OBJEK",
    "motor":"OBJEK",
    "mobil":"OBJEK",
    "buku":"OBJEK",
    "kopi":"OBJEK",
    "teh":"OBJEK",
    "mie":"OBJEK",
    "roti":"OBJEK",
    "apel":"OBJEK"
}


def lexical(sentence):

    words = sentence.lower().split()

    tokens = []
    unknown = []

    print("\n========== HASIL LEXER ==========\n")

    for word in words:

        if word in TOKENS:

            token = TOKENS[word]

            print(f"{word:<15} --> {token}")

            tokens.append(token)

        else:

            print(f"{word:<15} --> UNKNOWN")

            unknown.append(word)

            tokens.append("UNKNOWN")

    return tokens, unknown