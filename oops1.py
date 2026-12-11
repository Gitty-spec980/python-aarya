# class IOString():

#     def __init__(self):
#         self.strl=""

#     def get_string(self):
#         self.strl=input("Enter String- ")


#     def print_String(self):
#         print("Result is- ", self.strl.upper())


# strl=IOString()

# strl.get_string()
# strl.print_String()

class Employee:

    def __init__(self):
        print("Employee created")

    def __del__(self):
        print("Destructor called")

def Create_obj():
    print('Making Object...')
    obj= Employee()
    print('function end...')
    return obj


print('Calling Create_obj() function...')
obj=Create_obj()
print('Program End...')
















