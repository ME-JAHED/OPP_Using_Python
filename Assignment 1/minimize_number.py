n = int(input())
a = list(map(int, input().split()))
cont = 0
while(True):
    flag=True
    for i in range(n):
        if(a[i]%2!=0):
            flag=False
        else:
            a[i]//=2
    if(flag):
        cont+=1
    else:
        break
print(cont)
