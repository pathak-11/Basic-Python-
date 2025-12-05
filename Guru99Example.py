print('hello world Guru99')
Tup= (' Jan', 'Feb', 'March')
#to write an empty tupe, you need to write as two parentheses containing nothing
tup1 = ();
#For writing tuple for a single value, you need to include a comma, even though there is a single value. Also at the end you need to write a semicolon as shown below
# Tup1 = (50);
#Tuple indices begin at 0, and they can be concatenated, sliced and so on.
#Tuple Assignment

#python has tuple assignment feature which enables you to assign more than one variable at a time. in here, we have assigned tuple 1 with persons information like name, surnmae, birth year, etc. another tuple 2 with the values in it like number (1,2,3,....7).
#For example,
tup1 = ('Robert', 'Carlos', '1995', 'Terminator 1995' , 'Actor','Florida');
tup2 = (1,2,3,4,5,6,7);
print(tup1[0])
print(tup2[1:4])

#Packing and Unpacking
x = ("Guru99", 20, "Education") #tuple packing
(company, emp, profile) = x #tuple unpacking
print(company)
print(emp)
print(profile)

#Comparing tuples
#comparision operator in python can work with tuples.
#comparision starts with a first element of each tuple. if they dont compare to =,< or > then it proceed to the second element and so on.
#starts with comparing the first element from the tuples.

#case 1
a = (5,6)
b =(1,4)
if (a>b):print("a is bigger")
else: print('b is bigger')

 #case 2
a =(5,6)
b=(5,4)
if (a>b):print("a is bigger")
else: print('b is bigger')

#case 3
a =(5,6)
b=(6,4)
if (a>b):print("a is bigger")
else: print('b is bigger')

 #Case 1 comparison starts with a first element of each tuple. in this case 5>1, so the output a is bigger
# Case 2 comparison starts with a first element of each tuple, in this case 5>5 which is inconclusive. so it proceeds to the next element. 6>4, so the output a is bigger.

#Using tuples as keys in dictionaries
#since tuples are hashable and list is not, we must use tuple as the key if we need to create a composite key to use in a dictionary.
#example: we would come across a composite key if we need to create a telephone directpry that maps, first-name, last-name, pairs of telephone number, etc.
#assuming that we have declared the variables as last and first number, we could write a dictionary assignment statement as shown below:
#directory[last, first] = number
#inside the brackets, the expression is a tuple. we could use tuple assignment in a for loop to navigate this dictionary.
#for last, first in directory:
#print first, last, directory[last,first]
# THIS LOOP  navigates the keys in the directory, which are tuples. it assigns the elements of each tuple to last and first and then prints the name and corresponding telephone number.

#Tuples and dictionary
 #dictionary can return the list of tuples by calling items, where each tuple is a key value pair.

a ={'x':100, 'y':200}
b=list(a.items())
print(b)

#DELETING TUPLES
#tuples are immutable and cannot be deleted. you cant delete or remove items from a tuple. but deleting tuple entirely is possible by using the keyword. del

#SLICING OF TUPLES
#to fetch specific set of sub-elements from tuple or list, we use this unique function called slicing. slicing is not only applicable to tuple but also for array and list.
x= ('a','b','c','d','e')
print(x[2:4])

#SUMMARY
#python has tuple assignment feature which enables you to assign more than one variable at a time.
#packing and unpacking of tuples
#in packing, we place value into a new tuple while in unpacking we extract those vlaues back into variables.
#a comparison operator in python can work with tuples.
#using tuples as keys in dictionaries
##tuples are hashable, list are not
##we must use tuple as the key if we need to create a ocmposite ke yto use in a dicitonary
##dictionary cna return the list of tuples by calling items, where each tuple is a key value pair
# tuples are immutable and cant be deleted, you cant delete or remove items from a tuple. but deleting entire tuple is possible by using the keyword "del"
# to fetch specific sets of sub-element from tuple or list, we use this unique function called slicing.

#DICTIONARY IN PYTHON WITH SYNTAX & EXAMPLE
#dictionary is the unordered and changeable collection of data values that holds key-value pairs. each key-value pair in the dictionary maps the key to its associated value making it more optimized.
#a dictionary in python is declared by enclosing a comma separated list of key-value pairs using curly braces{}. python dictionary is classified into two elements: KEY AND VALUES
#KEYS  will be a single element
#VALUES can be a list or list within a list, numbers, etc.

Dict={'Tim':18, 'Charlie':12, 'Tiffany':22,'Robert':25}
print(Dict['Tiffany'])
#in code, we have dictionary name"Dict"
# we declared the name and age of the person in the dictionary, where name is "Keys" and age is the "Value"
#now run the code
#it retrieves the age of tiffany from the dictionary.

#Copying dictionary
Dict={'Tim':18, 'Charlie':12, 'Tiffany':22,'Robert':25}
Boys = {'Tim':18, 'Charlie':12, 'Robert':25}
Girls = {'Tiffany':22}
studentX=Boys.copy()
studentY=Girls.copy()
print (studentX)
print (studentY)

#we have the original dictionary (Dict) with the name and age of the boys and girls together
#but we want boys list separate from girls list, so we defined the element of boys and girls in a separate dictionary name "Boys" and "Girls"
#now again we have created new dictionary name"studentX" and "studentY", where all the keys and values of boy dictionary are copied into studentX and the girls will be copied in studentY
#so now you dont have to look into the whole list in the main dictionary to check who is a boy and who is girl, you just have to print studentX if you want boys list and studentY if you want girls list.
#so, when you run the studentX and studentY dictionary, it will give all the elements present in the dictionary of "boys" and "girls" separately.

Dict={'Tim':18, 'Charlie':12, 'Tiffany':22,'Robert':25}
Dict.update({"Sarah":9})
print(Dict)

Dict={'Tim':18, 'Charlie':12, 'Tiffany':22,'Robert':25}
del Dict['Charlie']
print (Dict)

#Dictionary items() Method
# the items() method returns a list of tuple pairs (Keys, Value) in the dictionary.

Dict={'Tim':18, 'Charlie':12, 'Tiffany':22,'Robert':25}
print("Students Name: %s" % list(Dict.items()))
#we use the code items() method for our Dict.
#when code was executed, it returns a list of items( keys and values) from the dictionary.

#Check if a given key already exists in a dictionary
#for a given list, you can also check whether our child dictionary exists in the main dictionary or not.
#here we have two sub-dictionaries "Boys" and "Girls", now we want to check whether our dictionary Boys exists in the main "Dict" or not.
#For that, we use the for loop method with else if method.

Dict={'Tim':18, 'Charlie':12, 'Tiffany':22,'Robert':25}
Boys = {'Tim':18, 'Charlie':12, 'Robert':25}
Girls = {'Tiffany':22}
for key in list(Boys.keys()):
    if key in list(Dict.keys()):
        print(True)
    else:
        print(False)

# the FORLOOP  in code checks each key in the main dictionary for Boys keys
# if it exists in the main dictionary, it should print true or else it should print false.
#when you execute the code, it will print 'True' three times, as we got three elements in our "Boys" dictionary
# so it indicates that the "Boys" exists in our main dictionary (Dict)

Dict={'Tim':18, 'Charlie':12, 'Tiffany':22,'Robert':25}
Boys = {'Tim':18, 'Charlie':12, 'Robert':25}
Girls = {'Tiffany':22}
Students = list(Dict.keys())
Students.sort()
for S in Students:
    print(":".join((S, str(Dict[S]))))




