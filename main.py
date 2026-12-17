lst=[2,4,3,5,7,6,9,8,11,14,12,10,13,11,15]
asclst=[]
dsclst=[]
for i  in range(len(lst)):
    for j in range(0,len(lst)):
      if lst[i]<lst[j]:
        flag=True
        small=lst[j]
        
if flag==True:
      asclst.append(lst[i])



print (asclst)
print(small)