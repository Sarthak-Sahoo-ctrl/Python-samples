class employee():
    language="python"
    salary="100k"
    
    def getinfo(self):
        print(f"this employee is learn {self.language} language and its salary is {self.salary}")
    @staticmethod
    def greet():
        print(f"hello, good morning")


sarthak=employee()

sarthak.getinfo()
sarthak.greet()
