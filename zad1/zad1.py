import csv

def minimalni(a):
    min=a[0]
    for number in a:
        if number<min & number>0:
          min=number
    return min

# Ako je csv zapravo samo 1 red brojeva kao u zad1.scv
# with open('zad1/zad1Matrica.csv', newline='\n') as csvfile:
#     reader = csv.reader(csvfile, delimiter=',')
#     P = [int(x) for row in reader for x in row if x.strip()] 

# Ako je csv prava matrica kao u zad1Matrica.csv
with open('zad1/zad1.csv') as csvfile:
    reader = csv.reader(csvfile, delimiter=',')
    P = [int(x) for row in reader for x in row if x.strip()] 

n = P[0]
P.remove(n)
counter = 0
numOfRows = 0
tempMatrixRow = []
Y = []
minimumNumbers = []

for element in P:
    tempMatrixRow.append(element)
    counter+=1
    if counter == 3:
       Y.append(tempMatrixRow) 
       minimumNumbers.append(minimalni(tempMatrixRow))
       numOfRows += 1
       tempMatrixRow = []
       counter = 0
      
for row in Y:
    print("\n",row)
print("\n",numOfRows)
print("\n",minimumNumbers)
