# =====================================
# PARSER
# Grammar:
# SUBJEK VERB OBJEK
# =====================================

def parsing(tokens):

    print("\n========== HASIL PARSER ==========\n")

    if "UNKNOWN" in tokens:

        print("Parser dihentikan.")
        print("Masih terdapat token UNKNOWN.")
        return

    if len(tokens) != 3:

        print("Kalimat tidak sesuai grammar.")
        print("Grammar : SUBJEK VERB OBJEK")
        return

    if tokens[0] == "SUBJEK" and \
       tokens[1] == "VERB" and \
       tokens[2] == "OBJEK":

        print("✓ Bahasa Sunda Terdeteksi")
        print("✓ Parsing Berhasil")
        print("✓ Kalimat VALID")

    else:

        print("✗ Syntax Error")
        print("Grammar yang diterima:")
        print("SUBJEK VERB OBJEK")