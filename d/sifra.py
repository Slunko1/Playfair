zdrojova_abeceda = ""

wild_cards = {
    "1": "QIEDENQ",
    "2": "QDVAQ",
    "3": "QTRIQ",
    "4": "QSTYRIQ",
    "5": "QPETQ",
    "6": "QSESTQ",
    "7": "QSEDEMQ",
    "8": "QOSEMQ",
    "9": "QDEVETQ",
    "0": "QNULAQ",
    " ": "QMEDZERAQ"
}

def ziskaj_wild_card(wild_card):
    return wild_cards.get(wild_card, "")

def vycisti_text(zasifrovany_text):
    for wild_card, cislo in wild_cards.items():
        zasifrovany_text = zasifrovany_text.replace(cislo, wild_card)

    return zasifrovany_text

def najdi_znak(tabulka, znak):
    for i in range(len(tabulka)):
        for j in range(len(tabulka[i])):
            if tabulka[i][j] == znak:
                return i, j

    return None

def vytvor_dvojice(text):
    # rozdelenie po dvojiciach
    dvojice = []
    for i in range(0, len(text), 2):
        dvojice.append(text[i:i + 2])

    return dvojice

def zasifruj(text, tabulka):
    cipher_text = ""
    for i in text:
        a_sur_x, a_sur_y = najdi_znak(tabulka, i[0])
        b_sur_x, b_sur_y = najdi_znak(tabulka, i[1])

        #ak je rovnaky riadok
        if a_sur_x == b_sur_x:
            if a_sur_y == 4:
                cipher_text += tabulka[a_sur_x][0]
            else:
                cipher_text += tabulka[a_sur_x][a_sur_y + 1]

            if b_sur_y == 4:
                cipher_text += tabulka[b_sur_x][0]
            else:
                cipher_text += tabulka[b_sur_x][b_sur_y + 1]

        #ak je rovnaky stlpec
        elif a_sur_y == b_sur_y:
            if a_sur_x == 4:
                cipher_text += tabulka[0][a_sur_y]
            else:
                cipher_text += tabulka[a_sur_x + 1][a_sur_y]

            if b_sur_x == 4:
                cipher_text += tabulka[0][b_sur_y]
            else:
                cipher_text += tabulka[b_sur_x + 1][b_sur_y]

        #obdlznik
        else:
            cipher_text += tabulka[a_sur_x][b_sur_y]
            cipher_text += tabulka[b_sur_x][a_sur_y]

    return cipher_text

def desifruj(text, tabulka):
    desifrovany_text = ""

    text = text.replace(" ", "")

    text = vytvor_dvojice(text)

    for i in text:
        a_sur_x, a_sur_y = najdi_znak(tabulka, i[0])
        b_sur_x, b_sur_y = najdi_znak(tabulka, i[1])

        #ak su v rovnakom riadku
        if a_sur_x == b_sur_x:
            if a_sur_y == 0:
                desifrovany_text += tabulka[a_sur_x][4]
            else:
                desifrovany_text += tabulka[a_sur_x][a_sur_y - 1]

            if b_sur_y == 0:
                desifrovany_text += tabulka[b_sur_x][4]
            else:
                desifrovany_text += tabulka[b_sur_x][b_sur_y - 1]

        #ak su v rovnakom stlpci
        elif a_sur_y == b_sur_y:
            if a_sur_x == 0:
                desifrovany_text += tabulka[4][a_sur_y]
            else:
                desifrovany_text += tabulka[a_sur_x - 1][a_sur_y]

            if b_sur_x == 0:
                desifrovany_text += tabulka[4][b_sur_y]
            else:
                desifrovany_text += tabulka[b_sur_x - 1][b_sur_y]

        #ak tvoria obdlznik
        else:
            desifrovany_text += tabulka[a_sur_x][b_sur_y]
            desifrovany_text += tabulka[b_sur_x][a_sur_y]

    # odstran x || q ak je medzi rovnakymi znakmi
    vysledok = ""
    for i in range(len(desifrovany_text)):
        znak = desifrovany_text[i]

        if znak == "X" and 0 < i < len(desifrovany_text) - 1:
            if desifrovany_text[i - 1] == desifrovany_text[i + 1]:
                continue

        if 0 < i < len(desifrovany_text) - 1 and znak == "Q":
            if desifrovany_text[i - 1] == "X" and desifrovany_text[i + 1] == "X":
                continue

        vysledok += znak

    desifrovany_text = vycisti_text(vysledok)

    return desifrovany_text

def vytvor_tabulku(key):
    tabulka = []
    abeceda = key

    #priprava znakov na naplnenie tabulky
    for znak in zdrojova_abeceda:
        if znak not in abeceda:
            abeceda += znak

    i = 0

    # naplnenie tabulky
    for column in range(5):
        tabulka.append([])

        for row in range(5):
            tabulka[column].append(abeceda[i])
            i += 1

    return tabulka


def osetri_kluc(key):
    key = key.upper()
    key = odstran_diakritiku(key)
    key = vymen_znaky(key)

    # odstranenie duplicitov a inych znakov ako znakov zdrojovej abecedy
    string = ""
    key_edited = ""
    for znak in key:
        if znak in zdrojova_abeceda:
            if znak not in string:
                string += znak
                key_edited += znak

    return key_edited

def odstran_diakritiku(text):
    text = text.replace("Á", "A")
    text = text.replace("Ä", "A")
    text = text.replace("Č", "C")
    text = text.replace("Ď", "D")
    text = text.replace("É", "E")
    text = text.replace("Í", "I")
    text = text.replace("Ĺ", "L")
    text = text.replace("Ľ", "L")
    text = text.replace("Ň", "N")
    text = text.replace("Ó", "O")
    text = text.replace("Ô", "O")
    text = text.replace("Ŕ", "R")
    text = text.replace("Š", "S")
    text = text.replace("Ť", "T")
    text = text.replace("Ú", "U")
    text = text.replace("Ý", "Y")
    text = text.replace("Ž", "Z")
    text = text.replace("Ě", "E")
    text = text.replace("Ů", "U")
    text = text.replace("Ř", "R")

    return text

def vymen_znaky(text):
    if "W" not in zdrojova_abeceda:
        text = text.replace("W", "V")
    if "J" not in zdrojova_abeceda:
        text = text.replace("J", "I")
    return text

def osetri_vstup_pre_desifrovanie(text):
    text = text.upper()
    text = vymen_znaky(text)
    text = odstran_diakritiku(text)

    novy_text = ""
    for znak in text:
        if znak in zdrojova_abeceda:
            novy_text += znak

    return novy_text

def osetri_vstup(text):
    text = text.upper()
    text = odstran_diakritiku(text)
    text = vymen_znaky(text)


    novy_text = ""
    for znak in text:
        if znak in wild_cards:
            novy_text += wild_cards[znak]
        elif znak in zdrojova_abeceda:
            novy_text += znak

    text = novy_text

    dvojice = []
    i = 0

    while i < len(text):
        a = text[i]

        if i + 1 >= len(text):
            if a == "X":
                b = "Q"
            else:
                b = "X"
            dvojice.append(a + b)
            i += 1

        elif text[i] == text[i + 1]:
            if a == "X":
                b = "Q"
            else:
                b = "X"
            dvojice.append(a + b)
            i += 1

        else:
            dvojice.append(text[i:i + 2])
            i += 2

    return dvojice

