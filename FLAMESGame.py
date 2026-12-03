prenom1 = str(input("Entrez le premier prénom : ")).lower().replace(" ", "")
prenom2 = str(input("Entrez le deuxieme prénom : ")).lower().replace(" ", "")
list1 = list(prenom1)
list2 = list(prenom2)
lettres_communes = []
for letter in list1 [:] :
   if letter in list2 :
      list1.remove (letter)
      list2.remove (letter)
      lettres_communes.append(letter)
print ("les lettres communes sont :",lettres_communes)
compteur = len(list1) + len(list2)
FLAMES = ["F","L","A","M","E","S"]
i= int (0)
while len(FLAMES) >1 :
    i = (i + compteur -1) % len (FLAMES)
    lettre_supprimee = FLAMES.pop(i)
    print (lettre_supprimee, "a été supprimé", "et les letrres restantes sont :", FLAMES)
if FLAMES [0] == "F" :
   print ("you are friends")
elif FLAMES [0] == "L" :
  print ("you are in love")
elif FLAMES [0] == "A" :
   print("you have affection for each other")
elif FLAMES [0] == "M" : 
  print ("you are married")
elif FLAMES [0] == "E" :
   print ("you are enemies")
else :
   print ("you are siblings")

