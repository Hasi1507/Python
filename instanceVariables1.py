class Employee:
    def __init__(self,name,emp_id):
        self.name=name
        self.emp_id=emp_id
        self.salary=5000 #extra variable to show deletion
        print("Constructor Initialized:")
        print(self.__dict__)

    def remove_salary(self):
         
#1.Deleting instance variable within the class
        del self.salary
        print("\nAfter deleting 'salary' within the class:")
        print(self.__dict__)

#Create object
e1=Employee("Anil Kumar",1001)

#2.Deleting instance variable from outside of the class
del e1.emp_id
print("\nAfter deleting 'emp_id' from outside of the class:")
print(e1.__dict__)

#Call Method to delete 'salary' from within the class
e1.remove_salary()
