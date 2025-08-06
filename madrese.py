from abc import ABC, abstractmethod
class School(ABC):
    @abstractmethod
    def __init__(self,name,age,height,weight):
        self.data={'name':name,'age':age,'height':height,'weight':weight}
    @abstractmethod
    def data(self):
        pass
class SchoolA(School):
    def __init__(self,name,age,height,weight):
        self.data={'name':name,'age':age,'height':height,'weight':weight}
    def data(self):
        return self.data
class SchoolB(School):
    def __init__(self,name,age,height,weight):
        self.data={'name':name,'age':age,'height':height,'weight':weight}
    def data(self):
        return self.data

class Avg:
    def __init__(self):
        self.numberA=[]
        self.numberB=[]
    def add_student(self,st):
        if isinstance(st,SchoolA):
             self.numberA.append(st.data)
             print("schoolA")
             print(len(self.numberA))
        elif isinstance(st,SchoolB):
            self.numberB.append(st.data)
            print("schoolB")
            print(len(self.numberB))
    def avreage(self):
        if self.numberA:
            total_age_a=0
            total_height_a = 0
            total_weight_a = 0
            for i in self.numberA:

                total_age_a+=i["age"]
                total_height_a+=i["height"]
                total_weight_a+=i["weight"]
            avg_age_a=total_age_a/len(self.numberA)
            avg_hegight_a= total_height_a/len(self.numberA)
            avg_weight_a= total_weight_a/len(self.numberA)
            print("schoolA Areage")
            print(f"Average Age: {avg_age_a}")
            print(f"Average Height: {avg_hegight_a}")
            print(f"Average Weight: {avg_weight_a}")
        if self.numberB:
            total_age=0
            total_height=0
            total_weight=0
            for i in self.numberB:
                total_age+=i["age"]
                total_height+=i["height"]
                total_weight+=i["weight"]
            avg_age=total_age/len(self.numberB)
            avg_hegight= total_height/len(self.numberB)
            avg_weight= total_weight/len(self.numberB)
            print("schoolB Areage")
            print(f"Average Age: {avg_age}")
            print(f"Average Height: {avg_hegight}")
            print(f"Average Weight: {avg_weight}")
        if avg_hegight_a > avg_hegight:
            print(f"school A")
        elif avg_hegight_a < avg_hegight:
            print(f"school B")
        elif avg_hegight_a==avg_hegight and avg_weight_a > avg_weight:
            print(f"school A")
        elif avg_hegight_a==avg_hegight and avg_weight_a < avg_weight:
            print(f"school B")
        else:
            print("same")





A1=SchoolA("ali",14,170,70)
A2=SchoolA("alireza",16,180,90)
B1=SchoolB("reza",15,160,65)
B2=SchoolB("reza",17,175,90)
avg1=Avg()
avg1.add_student(A1)
avg1.add_student(A2)
avg1.add_student(B1)
avg1.add_student(B2)
avg1.avreage()
