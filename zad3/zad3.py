import csv

#funkcija
def suma(a,B):
    suma=0
    if a=="prvi":
        for i in range(len(B)):
            suma=suma+B[i][0]
    elif a=="zadnji":
        for i in range(len(B)):
            suma=suma+B[i][len(B[0])-1]
    return suma

with open('zad3/zad3.csv', newline='\n') as csvfile:
    reader = csv.reader(csvfile, delimiter=',')
    K = [int(x) for row in reader for x in row if x.strip()] 

m = K[0]
n = K[1]
K.remove(n)
K.remove(m)

counter = 0
tempMatrixRow = []
finalMatrix = []

for element in K:
    tempMatrixRow.append(element)
    counter+=1
    if counter == n:
       finalMatrix.append(tempMatrixRow) 
       tempMatrixRow = []
       counter = 0

print(finalMatrix)
prvaSuma =suma("prvi",finalMatrix)
drugaSuma =suma("zadnji",finalMatrix)
print(prvaSuma)
print(drugaSuma)
print((prvaSuma+drugaSuma)/2)


