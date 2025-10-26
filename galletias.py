import time

x=0
print("te gustan las galletas?")
r1=input("comes galletas semanalmente?(si,no)")
if r1 =="si":
    x=x+1
elif r1 =="no":
    x=x+2
else:
    print ("tu eres tonto/a?")

r2=input("te gustan las galletas de chocolate?(si,no)")
if r2=="si":
    x=x+1
elif r2=="no":
    x=x+2
else:
    print ("tu eres tonto/a?")

r3=input("te identificas con el monstuo de las galletas?(si,no)")
if r3=="si":
    x=x+1
elif r3=="no":
    x=x+2
else:
    print ("tu eres tonto/a?")

print("procesando tu info...")
time.sleep(2.5)

if x==3 or x==4:
    print("Joder, tanto te molan las galletas? bajale 3.5±0,1 tonitos")
else:
    print("jajaja no te gustan las galetas tanto como pensabas, tonto que eres tonto")