t1 = (1,2,3)
t2 = (4,5)
print("Concatenation:", t1 + t2)
print("Repetition:", t1 * 2)
print("membership:", 2 in t1)


t = (10,20,30,40,50)
print("Indexing:",t[2])
print("Negative Indexing:", t[-1])
print("Slicing:", t[1:4])
print("Iteration:")
for i in t:
    print(i,end=" ")


t = (10,20,30)
#Tuples are immutable (cannot change value) 
#t[1] = 25   #This will give error
print("Original Tuple:",t)
#Deleting Tuple
del t
print ("Tuple deleted")


seq = [10,20,30,40]
t = tuple (seq)
print("Tuple:",t)
print("Length:",len(t))
print("Minimum:",min(t))
print("Maximum:",max(t))
