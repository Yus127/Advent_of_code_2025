file_path = 'input_1dec.txt' 

n = 50 
answ=0
with open(file_path, 'r') as file:
    content = file.read().splitlines()
    for cont in content:
        number= int(cont[1:])%100
        if cont[0] == "L":
            n=(n-number)%100
        
        else:
            n=(n+number)%100
        
        if n==0:
            answ+=1

print(answ)
