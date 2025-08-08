s=input()
count_left=0
count_right=0
ans=[]
new_string=""
for char in s:
    new_string+=char
    if("L"==char):
        count_left+=1
    elif("R"==char):
        count_right+=1
    if(count_right==count_left):
        ans.append(new_string)
        new_string=""
print(len(ans))
for i in ans:
    print(i)