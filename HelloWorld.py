print("Hello World!")
print("Welcome to Guru99")
print ("USA")
print(8*'\n')
print ('Welcome to Guru99')
print(8*'\n')
print('Welcome to Guru99')
print('Welcome to', end = ' ')
print ('Guru99', end = '!')
print('Python', end ='@')
print(1 *'\n')
a = 100
print(a)
#Declare a variable and initialize it
f = 0
print (f)
#re-declaring the variable works
f = 'guru99'
print(f)

#Different data types cannot be combined
a = 'guru'
b= 99
print(a+str(b))
#Declare a variable and initialize it
f = 101
print(f)
#Global vs. local variables in functions
def someFunction():
#global f
    f = 'I am learning Python'
    print(f)
someFunction()
print(f)
f = 11;
print(f)

print('Welcome to Guru99')
TextExample = 'Guru\t99'
print(TextExample)
print("Manually added space in string Guru 99")
TextEXample = "Use\tof\ttab\tto\tadd\tspace\tGuru\t99"
print(TextEXample)
print("unicode character of the tabs is")
Ord=ord('\t')
print(Ord)
TextExample="Guru+chr(9)+99"
print(TextExample)
import sys
print(sys.version)
print(sys.version_info[0])
print(platform.python_version_tuple())