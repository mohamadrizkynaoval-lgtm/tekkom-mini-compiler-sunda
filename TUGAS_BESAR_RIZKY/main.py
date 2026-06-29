from lexer import lexical
from parser import parsing

print("="*55)
print("        MINI COMPILER BAHASA SUNDA")
print("="*55)

kalimat = input("\nMasukkan Kalimat Sunda : ")

tokens, unknown = lexical(kalimat)

print("\n")

if len(unknown)==0:

    print("Bahasa Sunda Terdeteksi")

else:

    print("Bahasa Sunda Tidak Terdeteksi")

    print("\nKata yang tidak ada di kamus:")

    for i in unknown:
        print("-",i)

parsing(tokens)