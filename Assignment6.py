l = [10,20,30]
num = int(input("enter element:"))
print(num in l)
print(num not in l)


l = [10,20,30,40,50]
print("Indexing:",l[2])
print("Negative Indexing:",l[-1])
print("Slicing:",l[1:4])


l = [10,20,30]
l[1] = 25      #update
l.append(40)   #append
l.insert(1,15) #insert
l.remove(30)   #delete
print(l)


l1 = [1,2,3]
l2 = [4,5]
print("Concatation:", l1 + l2)
print("Repetition:",l1 * 2)
print("Length:",len(l1))
print("Max:",max(l1))
print("Min:",min(l1))
