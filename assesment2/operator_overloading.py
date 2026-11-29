# 1. What is Operator Overloading?
# Operator Overloading means giving a special meaning to an existing operator for user-defined objects (classes).

# Python mein hum operators ko customize kar sakte hain using special methods, also called Magic Methods or Dunder Methods.



# for example:-
# a = 10
# b = 20

# print(a + b)  # 30


# Yahan + operator integers ko add kar raha hai.

# But agar hum do objects ko add karein:


# class Student:
#     def __init__(self, marks):
#         self.marks = marks

# s1 = Student(80)
# s2 = Student(90)

# print(s1 + s2)

# O/p:- TypeError

# Python ko nahi pata ki do Student objects ko + operator se kaise add karna hai.

# Is problem ko solve karne ke liye Operator Overloading use hota hai.


# /////////////////////////////////////////////////////////////////////////////////////////////////
# 2. How to implement Operator Overloading?
# Python mein __add__() magic method use hota hai + operator overload karne ke liye.

# Example 1:-

# class Student:
#     def __init__(self, marks):
#         self.marks = marks

#     def __add__(self, other):
#         return self.marks + other.marks

# s1 = Student(80)
# s2 = Student(90)

# print(s1 + s2)

# O/p:- 170


# Internally Python kya karta hai?
# When you write:

# s1 + s2

# s1.__add__(s2)

# Yaani + operator ko humne apne according customize kar diya.




# Example 2:-

# class Student:
#     def __init__(self, name):
#         self.name = name

#     def __add__(self, other):
#         return self.name + " " + other.name   
    
# s1 = Student("John")
# s2 = Student("Doe")

# print(s1 + s2)

# Output:- John Doe
# When you write:
# s1 + s2
# Python internally calls:
# s1.__add__(s2)
    


# //////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# 3. Real-world Example: Adding Two Vectors
# Suppose we have two vectors:
# - Vector 1 = (10, 20)
# - Vector 2 = (30, 40)
# We want:
# (10,20) + (30,40) = (40,60)

# Code:-

# class Vector:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y

#     def __add__(self, other):
#         return Vector(
#             self.x + other.x,
#             self.y + other.y
#         )

#     def display(self):
#         print(f"({self.x}, {self.y})")

# v1 = Vector(10, 20)
# v2 = Vector(30, 40)

# v3 = v1 + v2

# v3.display()

# Output: (40, 60)



# ///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////



# 4. Important Magic Methods for Operator Overloading
#   Operator      	Magic Method	        Purpose
#       +	          __add__()         	Addition
#       -             __sub__()         	Subtraction
#       *	          __mul__()         	Multiplication
#       /	          __truediv__()	        Division
#       //            __floordiv__()	    Floor division
#       %	          __mod__()	            Modulus
#       **	          __pow__()	            Power
#       ==	          __eq__()	            Equal
#       !=            __ne__()	            Not equal
#       <	          __lt__()	            Less than
#       >	          __gt__()	            Greater than
#       <=	          __le__()	            Less than or equal
#       >=	          __ge__()	            Greater than or equa