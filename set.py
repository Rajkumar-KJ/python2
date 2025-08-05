# my_set = {1, 2, 3}



# my_set.add(4)                
# my_set.update([5, 6])        
# my_set.remove(2)             
# my_set.discard(10)         
# my_set.pop()               
# my_set.clear()               

# print(my_set)


a = {1, 2, 3}
b = {3, 4, 5}
a1=a.union(b)
a2=a.intersection(b)
a3=a.difference(b)
a4=a.symmetric_difference(b)
a5=a.issubset(b)
a6=a.issuperset(b)
a7=a.isdisjoint(b)


print(a1,a2,a3,a4,a5,a6,a7)

