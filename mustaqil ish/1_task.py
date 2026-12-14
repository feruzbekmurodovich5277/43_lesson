class Student:
    def __init__(self,first_name,last_name,age,student_id,course):
        self.__first_name = first_name
        self.__last_name = last_name
        self.__age = age
        self.__student_id = student_id 
        self.__course = course
    def get_full_name(self):
        return self.__first_name + " " + self.__last_name
    def get_age(self):
        return self.__age
    def get_student_id(self):
        return self.__student_id
    def get_course(self):
        return self.__course
    def set_age(self,age):
        if 18 <= age <= 30:
            self.__age = age
        else:
            print("Yosh 18 dan 30 gacha bo'lishi kerak!")
    def set_full_name(self,first_name,last_name):
        self.__first_name = first_name
        self.__last_name = last_name
    def increase_course(self):
        if self.__course < 4:
            self.__course += 1
            print("Kurs oshirildi!")
        else:
            print("Maksimal kurs 4!")
    def update_student_id(self,new_id):
        self.__student_id = new_id
        print("Student ID yangilandi!")
student1 = Student("Ali", "Valiyev", 20, 101, 2)
student1.set_full_name("Vali", "Aliyev")
print(student1.get_full_name())
student1.increase_course()
print(student1.get_course())
student1.update_student_id(202)
print(student1.get_student_id())                            