# Nytt välkomstprogram
print("Välkommen till Gröna Lund, vad heter du?")
namn = input("")
print("Hej", namn ,"hur gammal är du?")
age = int(input(""))

print("Hur lång är du")
height = int(input(""))


# Höjdcheck för gröna lund
if age >= 10:
    if height >= 140:
        print("Du når våra krav")
else:
    print("Du når inte våra krav")
                


# BMI kalkylatorn (med try)
print("Välkommen till nya BMI kalkylatorn")
print("Ange din längd")
a2 = int(input(""))
print("Ange din vikt i kg")
a1 = int(input(""))

a3 = a2 * a2
a4 = a1 / a3 * 10000

print("Ditt BMI är", a4)
    

# Räkna ut arean på en cirkel
print("Ange radiusen på cirkeln")
r = int(input(""))

try: 
    arean = r*r*3.14
    print("Arean på cirkeln är" ,arean)

except:
    print("Något gick fel, pröva igen")


# Kasta hur många tärningar använder vill att den ska kasta
print("Hur många tärningar vill du kasta?")
import random
times = int(input(""))
ett = 1

while ett < times:
    print(random.randint(1, 9))
    ett += 1




# Loop vid slutet (överkurs) fuckat
#print("Vad vill du att programmet ska repetera?")
print("Vad för ord vill du att den ska repetera?")
word = input("")

print("Hur många gånger vill du att den ska repetera?")
many = int(input(""))


for i in range(many):
    print(word)