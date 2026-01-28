import csv

def funkcija(a):
    suma=0
    for el in a:
        suma=suma+el
    return suma/len(a)

def minimum(a):
    min=a[0]
    for number in a:
        if number<min & number>0:
          min=number
    return min

with open('zad2/zad2.csv', newline='\n') as csvfile:
    reader = csv.reader(csvfile, delimiter=',')
    P = [int(x) for row in reader for x in row if x.strip()] 


n = P[0]
P.remove(n)

counter = 0
tempMatrixRow = []
finalMatrix = []

for element in P:
    tempMatrixRow.append(element)
    counter+=1
    if counter == n:
       finalMatrix.append(tempMatrixRow) 
       tempMatrixRow = []
       counter = 0

diagonalElements = []
# Enumarate omogucuje da znas koji index ima pojedini element
for outerIndex, row in enumerate(finalMatrix):
    for index, element in enumerate(row):
        if(outerIndex == index):
            diagonalElements.append(finalMatrix[outerIndex][index])

aritmetickaSredina = funkcija(diagonalElements)

if(aritmetickaSredina>finalMatrix[n-1][0]):    # -1 jer dimenzija je za 1 veca od indexa (index krece od 0)
    min = minimum(finalMatrix[0])
    print(min)
else:
    for index, row in enumerate(finalMatrix):
        finalMatrix[index][2] = 0
        print(finalMatrix)

