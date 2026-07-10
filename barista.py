drink_speciale = "VodkaRossa"
costo_drink = "5.50"
nome_barista = "Marco"
cliente_preferito = "Giacomino"
sconto_drink = "1.50"
analcolici = ["Limonata","Coca-Cola","Sprite"]
alcolici = ["Mojito","White Russian","Wodka"]

print ("Buonasera gentile utente il mio nome è"+" "+nome_barista+"e sono pronto a servirti!")
print ("Il nostro drink più figo è: "+str(drink_speciale))
print ("Provalo subbito alla modica cifra di "+str(costo_drink))
print ("\nI drink alcolici sono "+str(len(alcolici)))
print ("I drink analcolici sono "+str(len(analcolici)))
print ("\nIl suo Nome quale è")
nome_utente = input ()
print ("Buonasera"+" " +nome_utente)
print ("in che hanno sei nato?")
anno_utente = input ()
eta_utente = int(2026)-int(anno_utente)
print ("Bene allora hai" + " " +str(eta_utente)+ " " +str ("anni"))
drink_disponibili=[]
if eta_utente <18:
    print ("\nQuindi sei minorenne e puoi bere solo drink analcolici")
    drink_disponibili += analcolici
else:
    print ("\nQuindi sei maggiorenne e puoi bere sia drink analcolici sia drink alcolici")
    drink_disponibili = analcolici+alcolici
print("\nEcco i drink consigliati per te:")
for drink_disponibile in drink_disponibili:
    print(drink_disponibile)
drink_scelto = input ()
if drink_scelto in drink_disponibili:
   print ("Hai scelto "+drink_scelto+" . Buon aperitivo "+nome_utente+"!")
else:
    print("Mi spiace, il drink "+drink_scelto+" non è disponibile")




