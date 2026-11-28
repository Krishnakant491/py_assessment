# Python mein Delegation ka matlab hota hai: ek class apna kaam khud perform karne ke bajaye
# kisi doosri class ya object ko delegate (hand over) kar deti hai.

# Simple words mein:

# Instead of doing the work yourself, ask someone else to do it."


# 1. Real-life example
# Suppose tum ek company ke manager ho.
# - Manager ko email send karna hai.
# - Manager khud email send nahi karta.
# - Woh email ka kaam EmailService ko de deta hai.
# Yahi delegation hai.


# Code Example:-
# class EmailService:

#     def send_email(self, message):
#         print(f"Email sent: {message}")


# class Manager:
#     def __init__(self):
#         self.email_service = EmailService()

#     def notify(self, message):
#         self.email_service.send_email(message)


# manager = Manager()

# manager.notify("Meeting at 10 AM")

# O/P:- Email sent: Meeting at 10 AM


# Code samjho
# 1. EmailService class email send karne ki responsibility handle karti hai.
# 2. Manager class ke paas EmailService ka object hai.
# 3. Manager ke notify() method mein email send karne ka kaam EmailService ko de diya.
# 4. Manager ko email sending ka internal logic pata hone ki zarurat nahi.


# ////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# 2. Delegation using getattr()
# Python mein delegation ka ek interesting use __getattr__() ke through bhi hota hai.

# class Engine:

#     def start(self):
#         print("Engine started")


# class Car:
#     def __init__(self):
#         self.engine = Engine()

#     def __getattr__(self, name):
#         return getattr(self.engine, name)

# car = Car()

# car.start()

# O/P:- Engine started



# Yahan kya hua?
# - Python ne car.start() call kiya.
# - Car class mein start() method nahi mila.
# - Python ne __getattr__() call kiya.
# - __getattr__() ne request Engine object ko forward kar di.
# - Engine ka start() execute ho gaya.


# ////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# Suppose tumhare paas 3 classes hain:

# class Engine:
#     def start(self):
#         print("Engine started")


# class XYZ:
#     def start2(self):
#         print("XYZ started")


# class Car:
#     def __init__(self):
#         self.engine = Engine()
#         self.xyz = XYZ()

#     def __getattr__(self, name):
#         return getattr(self.engine, name)


# car = Car()

# car.start()
# car.start2()

# Ab kya hoga?
# 1. car.start()
# - Python Car class mein start() search karega.
# - Nahi mila, toh __getattr__() call hoga.
# - name = "start" milega.
# - getattr(self.engine, "start") execute hoga.
# - Engine ka method execute ho jayega.
# Output:- Engine started

# 2. car.start2()
# - Python Car class mein start2() search karega.
# - Nahi mila, toh __getattr__() call hoga.
# - name = "start2" milega.
# - getattr(self.engine, "start2") execute hoga.
# - Lekin Engine class mein start2() method exist hi nahi karta.
# Output:- AttributeError: 'Engine' object has no attribute 'start2'

# Toh XYZ class ka kya hoga?
# Abhi tumhara __getattr__() sirf Engine ko delegate kar raha hai.
# Agar ham chahte hai ki Engine aur XYZ dono ke methods accessible hon, toh aise kar sakte hai:-


# class Engine:

#     def start(self):
#         print("Engine started")

# class XYZ:

#     def start2(self):
#         print("XYZ started")

# class Car:
#     def __init__(self):
#         self.engine = Engine()
#         self.xyz = XYZ()

#     def __getattr__(self, name):

#         if hasattr(self.engine, name):
#             return getattr(self.engine, name)

#         if hasattr(self.xyz, name):
#             return getattr(self.xyz, name)


# car = Car()

# car.start()
# car.start2()

# Output:- 
# Engine started
# XYZ started

# Important 
# getattr(object, name) hamesha usi object ke andar requested attribute search karta hai.


# /////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# 3.   Delegation                             vs           Inheritance
#      HAS-A relationship	                               IS-A relationship
#      Object doosre object ko kaam deta hai	           Child class parent ke features inherit karti hai
#      Composition use hota hai	                           Inheritance use hota hai
#      Flexible design	                                   Parent-child hierarchy

# Example:
# - Car HAS-A Engine → Delegation / Composition
# - Dog IS-A Animal → Inheritance

# /////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# 4. Practice question
# Is code ko dekho:

# class Printer:
#     def print_document(self, document):
#         print(f"Printing: {document}")


# class Computer:
#     def __init__(self):
#         self.printer = Printer()

#     def print_file(self, file):
#         # write a statement here todo


# computer = Computer()
# computer.print_file("Report.pdf")

# Question: Computer class ke andar printing ka kaam Printer class ko kaise delegate karoge?
# self.printer.print_document(file)


# ///////////////////////////////////////////////////////////////////////////////////////////////////////////////////