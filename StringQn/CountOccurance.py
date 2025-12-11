a=[4,2,6,12,2,8,4]
count=0
dupEle=[]
duplicates=[]
for i in a:
    if i in dupEle:
        count=count+1
        duplicates.append(i)
    else:
        dupEle.append(i)
print("duplicate count:" ,count)
print("duplicates:", duplicates)
    
    
    