''' List in Python '''

# List is a collection of items
marks = [95, 98, 97, 99, 96]
print(marks) #print list
print(type(marks)) #type of marks
print(len(marks)) # length of list
print(marks[0]) #accessing list
print(marks[1])
print(marks[2])
print(marks[3])
print(marks[4])

marks[4] = 200
print("Updated marks: ", marks[4])
print(marks[4])

student = ["Vrijendra", "Kumar", "Singh", 21, True]
print(student)
print(type(student))
print(len(student))



marks = [95, 98, 97, 99, 96]
## sort
marks.sort()
print('sorted marks: ', marks)
print('min marks: ', min(marks))
print('max marks: ', max(marks))
print('sum marks: ', sum(marks))
print('average marks: ', sum(marks)/len(marks)) 

print(marks)


#reverse
marks.sort(reverse=True)
print('reverse marks: ', marks)

list=[5,6,7]
list.insert(2,100) #insert at index 2
print(list)

#remove at index 2
list.pop(2)
print(list)

#remove element
list.remove(6)
print(list)


#tuple

tup = (87, 64, 33, 95, 76)
print(tup)
print(type(tup))
print(len(tup))
print(tup[0])
print(tup[1])
print(tup[2])
print(tup[3])
print(tup[4])   
tup[4] = 200
print(tup)



