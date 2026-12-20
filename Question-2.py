d={}
for i in range(10):
    a=int(input())
    l=[]
    for j in range(1,a+1):
        if a%j==0:
            l.append(j)
        d[a]=l
print("The dictionary is : d = ",d)            
