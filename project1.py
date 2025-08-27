#student Report Card System
class Student:
    def __init__(self,name,roll_no,marks):
        self.name=name
        self.roll_no=roll_no
        self.marks=marks

    def calculate_total(self):    
        return sum(self.marks)
    
    def calculate_percentage(self):  
        total=self.calculate_total ()
        percentage=(total / 300) * 100   
        return percentage
    
   
    def calculate_grade(self, percentage):  # accept percentage as parameter
        if percentage >= 90 and percentage <= 100:
            return "A+"
        elif percentage >= 80 and percentage < 90:
            return "A"
        elif percentage >= 70 and percentage < 80:
            return "B"
        elif percentage >= 60 and percentage < 70:
            return "C"
        elif percentage >= 50 and percentage < 60:
            return "D (just pass)"
        else:
            return 'fail'
        
    def display_report(self):
        print('Student Report Card')
        print(f"Name {self.name}")
        print(f"roll no {self.roll_no}")
        total=self.calculate_total()
        percentage=self.calculate_percentage()
        grade=self.calculate_grade(percentage)
        print(f"Total marks {total}")
        print(f"percentage {percentage:.2f}")
        print(f"grade {grade}")
#inputs
name=input("enter the student name :-")
roll_no=int(input("enter the roll no :- "))       
marks=list(map(int,input("enter the marks ").split()))

std1=Student(name,roll_no,marks)


std1.display_report()

    

    

    