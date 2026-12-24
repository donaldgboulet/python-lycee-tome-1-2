# Chapitre 6 — Chaînes de caractères : analyse d'un texte
# Python au lycée – tome 1

# ----- Activité 1 : Pluriels des mots -----
"""Objectifs : écrire petit à petit un programme qui renvoie le pluriel d’un mot donné."""
#-------- 1 --------
mot0 = "Chat" 
print(mot0 + "s")

#-------- 2 --------
mot1 = "Souris"
print(mot1[5])
for i in range(len(mot0)):
    if len(mot0[i-1]) == "s":
        print(mot0)
    else:
        print(mot0 + "s")
    break


#-------- 3 --------
def pluriel_al(mot3):
    #for i in range(len(mot3)):
    if (mot3[-2:]) == "al":
        return mot3[0:-2]+"aux"
    else:
         if (mot3[-1]) == "s":
             return mot3
         else:
            return mot3 + "s"

mot3 = input("Veuilez entre le mot svp: ") 
pluriel_al(mot3)

#-------- 4 --------
def met_au_pluriel(mot):
    resultat = pluriel_al(mot)
    return resultat
mot = input("Veuilez entre le mot svp: ")
resultat_final = met_au_pluriel(mot)
print(resultat_final)
print(met_au_pluriel("Canal"))
print(met_au_pluriel("Voitures"))
print(met_au_pluriel("Enfant"))


#-------- 5 --------
def affiche_conjuguaison(verbe):
    if verbe[-2:]== "er":
        print("Je "+verbe[0:-2]+ "e")
        print("Tu "+verbe[0:-2]+ "es")
        print("Il/Elle "+verbe[0:-2]+ "e")
        print("Nous "+verbe[0:-2]+ "ons")
        print("Vous "+verbe[0:-2]+ "ez")
        print("Ils/Elles "+verbe[0:-2]+ "ent")
    else:
        print("Ce n'est pas un verbe du premier groupe.")
    
verbe = input("Veuillez entrez un verbe du premier groupe Svp: ")    
affiche_conjuguaison(verbe)





# ----- Activité 2 :Jeux de mots --8##---
""" Objectifs : manipuler des mots de façon amusante """

# 1:-) 1. Distance entre deux mots.


def distance_hamming(mot1,mot2):
    compteur = 0
    for i in range(len(mot1)):
            if mot1[i] != mot2[i]:
                compteur +=1
    return compteur   
    
mot1 = input("Veuillez entrez le premier mot que vouz vouliez calculer la distance: ")
mot2 = input("Veuillez entrez le deuxieme mot que vouz vouliez calculer la distance: ")
print(distance_hamming(mot1,mot2))
print(distance_hamming("SAPIN","LAPIN"))
print(distance_hamming("JAPON","SAVON"))
print(distance_hamming("LAPIN","SATIN"))


# 2:-) 2. Le Latin-cochon

def latin_cochon(mot):
    
    if mot[0] in "aeiuoyEAIUYO":
            print("Votre mot commence par une Voyelle pas besoin alors d'appliquer le latin cochon Merci")
            return mot.upper()
    else:
        mot = mot[0:]
        new_mot = mot[1:] + mot[0].lower() +"um"
        return new_mot.upper()
#mot = input("Veuillez entrez votre mot: ")   
print(latin_cochon("Bonjour"))
print(latin_cochon("VITRE"))
print(latin_cochon("Orange"))


# 3:-) 3. Le Verlan

def verlan(mot):
    mot = mot[::-1]
    return mot.upper()
    
print(verlan("Tocard"))
    

# 4:-) 4. Palindrome

def est_un_palindrome(mot):
    if mot == mot[::-1]:
         return True
        # print("Le mot",mot," est pas  palindrome")
    else:
        return False
        #print("Le mot",mot,"n'est pas palindrome")
        
print(est_un_palindrome("bonjour"))
print(est_un_palindrome("kayak"))


# ----- Activité 3 : Activité 3 (ADN)s ---



""".
Une molécule d’ADN est formée d’environ six milliards de nucléotides. L’ordinateur est donc un
outil indispensable pour l’analyse de l’ADN. Dans un brin d’ADN il y a seulement quatre types de
nucléotides qui sont notés A, C, T ou G. Une séquence d’ADN est donc un long mot de la forme :
TAATTACAGACCTGAA.."""  


# 1:-) 

def presence_de_A(sequence):
    if "A" in sequence:
        return True
    else:
        return False
print(presence_de_A("TAATTACAGACCTGAA"))
print(presence_de_A("ATGGTGCATCTGACTCCTGAGGAGAAGTCTGCCGTTACTGCCCTGTGGGGCAAGGTGAACGTGGATGAAGTTGGTGGTGAGGCCCTGGGCAGG"))
print(presence_de_A("CTTGCT"))


# 2:-)
def position_de_AT(sequence):
    #if sequence in presence_de_A:
    for i in range(len(sequence)-1):
        if sequence[i] == "A":
            if sequence[i+1] == "T":
                return i
    return None 
print(position_de_AT("CTTATGCT"))
print(position_de_AT("GATATAT"))
print(position_de_AT("GACCGTA"))


# 3:-)
def  position(code,sequence):
    for i in range(len(sequence)):
        if sequence[i:i+len(code)]==code:
            return i
    return None

print(position("GG","GACCGTA"))
print(position("GG","CTTATGGCT"))
print(position("CC","CCTTATGCTGGG"))


# 4:-)
def  coupable(code,sequence):
    for i in range(len(sequence)):
        if sequence[i:i+len(code)]==code:
            return i
    return None

print(coupable("CATA","CCTGGAGGGTGGCCCCACCGGCCGAGACAGCGAGCATATGCAGGAAGCGGCAGGAATAAGGAAAAGCAGC"))
print(coupable("CATA","CTCCTGATGCTCCTCGCTTGGTGGTTTGAGTGGACCTCCCAGGCCAGTGCCGGGCCCCTCATAGGAGAGG"))
print(coupable("CATA","AAGCTCGGGGAGGTGGCCAGGCGGCAGGAAGGCGCACCCCCCCAGTACTCCGCGCGCCGGGACAGAATGCC"))
print(coupable("CATA","CTGCAGGAACTTCTTCTGGAAGTACTTCTCCTCCTGCAAATAAAACCTCACCCATGAATGCTCACGCAAG"))
print("############")

print(coupable("ATGC","CCTGGAGGGTGGCCCCACCGGCCGAGACAGCGAGCATATGCAGGAAGCGGCAGGAATAAGGAAAAGCAGC"))
print(coupable("ATGC","CTCCTGATGCTCCTCGCTTGGTGGTTTGAGTGGACCTCCCAGGCCAGTGCCGGGCCCCTCATAGGAGAGG"))
print(coupable("ATGC","AAGCTCGGGGAGGTGGCCAGGCGGCAGGAAGGCGCACCCCCCCAGTACTCCGCGCGCCGGGACAGAATGCC"))
print(coupable("ATGC","CTGCAGGAACTTCTTCTGGAAGTACTTCTCCTCCTGCAAATAAAACCTCACCCATGAATGCTCACGCAAG"))

# La coupable est Mlle Rose : elle est la seule (avec le Colonel Moutarde) à avoir les deux codes CATA et ATGC,
# mais chez elle les deux positions sont vraiment éloignées (position 6 et 59, soit 53 d'écart),
# contrairement au Colonel Moutarde où elles sont presque collées (34 et 37, seulement 3 d'écart) probablement une coïncidence.
# Et  Mme Pervenche, M. Leblanc ne sont pas du tout des coupable car le brin "CATA", n'apparait par dans leur ADN du coup la fonction renvoir None pourles deux 



# ===== Chapitre 6 - Activité 4 : Majuscules / minuscules =====
""" Objectifs : convertir un mot en majuscules ou en minuscules. """


# --- Q1 : décodage du message secret ---
# Réponse : "Python est symp@"


# --- Q2 : afficher les caractères codés de 33 à 127 ---
# (décommente ces 2 lignes pour voir la table ASCII)
# for i in range(33, 128):
#     print(i, "=", chr(i))


# --- Q3 : réponses ---
# chr(ord("a") - 32) = "A"
# chr(ord("B") + 32) = "b"


# --- Q4 : lettre_majuscule ---
def lettre_majuscule(carac):
    """Transforme une lettre minuscule en sa majuscule."""
    return chr(ord(carac) - 32)


# --- Q5 : majuscules ---
def majuscules(phrase):
    """Met toute une phrase en MAJUSCULES."""
    resultat = ""
    for carac in phrase:
        if carac in "abcdefghijklmnopqrstuvwxyz":
            resultat = resultat + chr(ord(carac) - 32)
        else:
            resultat = resultat + carac
    return resultat


# --- Q5 : minuscules ---
def minuscules(phrase):
    """Met toute une phrase en minuscules."""
    result = ""
    for carac in phrase:
        if 65 <= ord(carac) <= 90:
            result += chr(ord(carac) + 32)
        else:
            result += carac
    return result


# --- Q6 : formate_prenom_nom ---
def trouve_espace(chaine):
    """Renvoie la position du premier espace d'une chaîne."""
    for i in range(len(chaine)):
        if chaine[i] == " ":
            return i


def formate_prenom_nom(personne):
    """Met un 'prenom nom' au format 'Prenom NOM'."""
    pos = trouve_espace(personne)
    nom = personne[pos + 1:]
    nom = majuscules(nom)
    prenom = personne[0:pos]
    prenom = minuscules(prenom)
    prenom = lettre_majuscule(prenom[0]) + prenom[1:]
    return prenom + " " + nom


# --- Tests ---
print(lettre_majuscule("a"))                 # A
print(majuscules("Bonjour le monde !"))      # BONJOUR LE MONDE !
print(minuscules("PAPA EST DEVENU RICHE"))   # papa est devenu riche
print(formate_prenom_nom("harry Potter"))    # Harry POTTER
print(formate_prenom_nom("LORD Voldemort"))  # Lord VOLDEMORT


# ===== Chapitre 6 - Activité 5 : Détection de la langue d'un texte =====
""" Objectifs : déterminer la langue d'un texte à partir de l'analyse
    des fréquences d'apparition des lettres. """


# --- 1 : occurrences_lettre ---
def occurrences_lettre(lettre, phrase):
    """Compte combien de fois 'lettre' apparaît dans 'phrase'."""
    compteur = 0
    for carac in phrase:
        if carac == lettre:
            compteur += 1
    return compteur


# --- 2 : nombre_lettres ---
def nombre_lettres(phrase):
    """Compte le nombre total de lettres A-Z (sans espaces ni ponctuation)."""
    compteur = 0
    phrase = phrase.upper()
    for carac in phrase:
        if carac in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            compteur += 1
    return compteur


# --- 3 : pourcentage_lettre (fréquence d'apparition) ---
def pourcentage_lettre(lettre, phrase):
    """Renvoie le pourcentage d'apparition de 'lettre' dans 'phrase'."""
    occurrences = occurrences_lettre(lettre, phrase)
    total = nombre_lettres(phrase)
    return (occurrences / total) * 100


# --- 4 : affiche_frequences + détection de langue ---
def affiche_frequences(phrase):
    """Affiche la fréquence (%) de chaque lettre A-Z de la phrase."""
    for carac in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        print(carac, ":", pourcentage_lettre(carac, phrase))


# --- Tests de base ---
print(pourcentage_lettre("E", "ESPRIT ES TU LA"))   # 16.66...


# --- Détection des 4 textes (E haut, K/W ... → langue) ---

# Texte 1 → FRANÇAIS  (E=17%, K=0, W=0)
affiche_frequences("""TMAIER BERACUO RSU NU REBRA PRCEEH EIANTT NE ONS EBC NU GAOFREM EIMATR RERNAD APR L
RDUOE LAHECLE UIL TTNI A EUP SREP EC LGNGAEA TE RBONUJO ERMNOUSI DU UBRACEO QUE OVSU""")

# Texte 2 → ALLEMAND  (K=1.9%, W=1.9%)
affiche_frequences("""WRE TREITE SO TSPA CUDHR AHNCT UND WIND SE STI RED AEVRT MTI ESEIMN IDNK RE ATH END
NEABNK WLOH IN EMD AMR ER AFTSS HIN IHSERC RE AHTL HIN MRWA EINM SHNO SAW SRTIBG UD SO""")

# Texte 3 → ESPAGNOL  (A=12.5%)
affiche_frequences("""DSNOACAIF ORP ANU DAEDALRI DNAAEIMTI EQU NNCOSETE EL RSTEOUL SMA AACTFAITNS UQE LE
TSVAO OINSRVUE DE US ANIGIICANOM EIORDP TOOD RTEIENS RPO LE ITOABOLRROA ED QIUAMALI""")

# Texte 4 → ANGLAIS  (mots : DNA=AND, TEH=THE, SIFH=FISH)
affiche_frequences("""IMTRUESMME DNA TEH LNGIIV SI EYAS SIFH REA GJPNUIM DNA HET TTNOCO IS GHIH OH OUYR DDADY
SI IRHC DAN ROUY MA SI DOGO GKOILON OS USHH LTLIET BBYA NDOT OUY CYR NEO OF HESET""")