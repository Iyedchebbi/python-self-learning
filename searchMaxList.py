L = [3,6,2,8,4,10,35,-9,]
maxi = L[0] 
for i in range(len(L)):
    if L[i] > maxi:
        maxi = L[i]
print(f"the maximum is {maxi}")