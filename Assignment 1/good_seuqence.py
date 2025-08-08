n=input()
a = list(map(int, input().split()))
dictionary={}
ans=0
for val in a:
    dictionary[val]=0
for val in a:
    if(val in dictionary):
        dictionary[val]+=1
for val,cont in dictionary.items():
    if(val<cont):
        ans+=cont-val
    elif(cont<val):
        ans+=cont
print(ans)