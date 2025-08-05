my_list = []
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print(my_list)
#to insert an element at a specific index
my_list.insert(2, 15)
# extending the list with another list
my_list.extend([50, 60, 70])    
print(my_list)
my_list.pop()  # removes the last element
print("After popping last element:", my_list)
#sorting the list
my_list.sort()  # sorts the list in ascending order
print("Sorted list:", my_list)
#finding the index of an element
index_of_30 = my_list.index(30)
print("Index of 30:", index_of_30)
