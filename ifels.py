a = 0

while a < 5:
    
    a += 1
    
    if a == 2:
        continue
    
    print('value of a is ' + str(a))
    
    courses = ['python', 'java', 'react', 'sql']

for a in courses:
    
    if a == 'java':
        continue
        
    print('the value course is ' + a)
    
x = "awesome"

def myfunc():
  print("Python is " + x)

myfunc()

mylist =['apple','banana','cherry','mango','watermelan',"apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]

print(mylist)
print(type(mylist))
print(mylist[1])
print(mylist[3])
print(mylist[3:4])
mylist[1] = 'kishmish'
print(mylist)

# mylist.remove("cherry")
print(mylist)
# del mylist[1]
# mylist.clear()
print(mylist)

mylist.pop()
print(mylist)
mylist.remove('mango')
print(mylist)

for x in mylist:
    print(x)
    
for i in range(len(mylist)):
    print(mylist[i]) 
       
newlist = []
for  b in mylist:
    if 'a' in b:
        newlist.append(b)
print(newlist)      

fruits = ["apple", "banana", "cherry", "kiwi", "mango"]

newlist = [x for x in fruits if "a" in x]

print(newlist)     