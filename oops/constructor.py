class employee():
    language="python"
    salary="100k"
    def __init__(self,name,language,salary):
        self.salary=salary
        self.language=language
        self.name=name
        print(" ")
    def getinfo(self):
        print(f"this employee is learn {self.language} language and its salary is {self.salary}")
    def greet(self):
        print(f"hello, good morning")


sarthak=employee("sarthak",employee.language,employee.salary)
print(sarthak.name,sarthak.language,sarthak.salary)

sarthak.getinfo()
sarthak.greet()
