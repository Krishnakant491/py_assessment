# 1. What is Exception Handling?
# Exception Handling is a mechanism used to handle runtime errors without stopping the entire program unexpectedly.

# a = 10
# b = 0
# print(a / b)
# print("Program End")

# output:- ZeroDivisionError: division by zero
# Yahan 10 / 0 ki wajah se exception generate hua aur Program End execute nahi hua.

# Exception Handling use karke hum is error ko handle kar sakte hain.



# /////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# 2. try and except
# Python mein exception handle karne ke liye try and except use hote hain.

# try:
#     a = 10
#     b = 0

#     print(a / b)

# except:
#     print("Something went wrong!")

# print("Program End")


# output:-    Something went wrong!
#             Program End

# How does it work?
# 1. try: Is block mein risky code likhte hain.
# 2. except: Agar try block mein exception aata hai, toh except execute hota hai.
# 3. Exception handle hone ke baad program aage execute hota hai.




# ///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# 3. Types of Exceptions in Python
# Python mein bahut saare built-in exceptions available hain.

# ____________________________________________________________
# |        Exception        |        Reason                   |
# |-------------------------|---------------------------------|
# |   `ZeroDivisionError`   |     Number divided by zero      |
# |    `ValueError`         |     Invalid value               |
# |    `TypeError`          |     Invalid data type operation |
# |    `IndexError`         |     List index out of range     |
# |    `KeyError`           |     Dictionary key not found    |
# |    `NameError`          |     Variable not defined        |
# |    `FileNotFoundError`  |     File does not exist         |
# |    `AttributeError`     |     Attribute does not exist    |
# |    `ImportError`        |     Import failed               |
# |-----------------------------------------------------------|



# Example 1: ZeroDivisionError
# try:
#     print(10 / 0)

# except ZeroDivisionError:
#     print("Cannot divide by zero")



# Example 2: ValueError
# try:
#     num = int("Hello")

# except ValueError:
#     print("Please enter a valid number")


# Example 3: IndexError
# arr = [10, 20, 30]

# try:
#     print(arr[5])

# except IndexError:
#     print("Index does not exist")




# /////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# 4. Multiple except Blocks

# try:
#     a = int(input("Enter first number: "))
#     b = int(input("Enter second number: "))

#     print(a / b)

# except ValueError:
#     print("Please enter numbers only")

# except ZeroDivisionError:
#     print("Cannot divide by zero")

# except Exception:
#     print("Something went wrong")


# Yahan:
# - ValueError: Jab user invalid input deta hai.
# - ZeroDivisionError: Jab denominator zero hota hai.
# - Exception: Other exceptions ko handle karta hai.

# Important: Specific exceptions ko pehle aur generic Exception ko last mein likhna chahiye.




# /////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# 5. else Block
# else block tab execute hota hai jab try block successfully execute ho jata hai aur koi exception nahi aata.

# try:
#     a = 10
#     b = 2

#     result = a / b

# except ZeroDivisionError:
#     print("Cannot divide by zero")

# else:
#     print("Result:", result)
#     print("No exception occurred")



# ////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


# 6. finally Block
# finally block hamesha execute hota hai, chahe exception aaye ya nahi.


# try:
#     a = 10
#     b = 0

#     print(a / b)

# except ZeroDivisionError:
#     print("Cannot divide by zero")

# finally:
#     print("This block always executes")

# output:-  Cannot divide by zero
#           This block always executes


# ___________________________________________________________
# |        Block        |       When it executes            |
# |---------------------|-----------------------------------|
# |      try            |    Risky code execute karta hai   |
# |      except         |    Exception aane par             |
# |      else           |    Exception nahi aane par        |
# |      finally        |    Normally har situation mein    |
# |---------------------------------------------------------|



# /////////////////////////////////////////////////////////////////////////////////////////////////////////////////////



# 7. raise Keyword
# raise keyword ka use manually exception generate karne ke liye hota hai.

# age = 15

# if age < 18:
#     raise ValueError("Age must be 18 or above")

# print("You are eligible")

# output:- ValueError: Age must be 18 or above

# Yahan humne khud exception generate kiya.


# Another Example:-
# def withdraw(balance, amount):

#     if amount > balance:
#         raise Exception("Insufficient Balance")

#     return balance - amount

# print(withdraw(1000, 1500))



# ///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


# 8. Custom Exceptions
# Python mein hum apni khud ki exception classes bhi create kar sakte hain.

# Iske liye Exception class ko inherit karna padta hai.

# Example:-

# class InvalidAgeError(Exception):            #Exception class ko inherit kiya
#     pass

# def check_age(age):

#     if age < 18:
#         raise InvalidAgeError("Age must be 18 or above")

#     print("Eligible")

# try:
#     check_age(15)

# except InvalidAgeError as e:
#     print(e)


# output:- Age must be 18 or above






# Another Example:- 
# class InvalidAgeError(Exception):
#     pass

# def check_age(age):

#     if age < 18:
#         raise InvalidAgeError("Age must be 18 or above", "second param", 3)

#     print("Eligible")

# try:
#     check_age(15)

# except InvalidAgeError as e:
#     print(e)




# Yahan:
# - InvalidAgeError hamari custom exception class hai.
# - Exception Python ki built-in exception class hai.
# - raise exception generate karta hai.
# - except exception handle karta hai.



# ///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


# 9. Exception Hierarchy in Python
# Python mein exceptions ek hierarchy follow karte hain.

# BaseException
#    |
#    V
# Exception

# Simplified hierarchy. These are subclasses of Exception, with some having their own child exceptions.

# Important interview question: Why should we not use except BaseException?

# Because BaseException also includes exceptions such as KeyboardInterrupt and SystemExit, which normally should not be swallowed by application-level error handling.





# ///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////



# 10. Complete Practical Example
# Let's create a simple banking withdrawal system.


# class InsufficientBalanceError(Exception):
#     pass

# class Bank:

#     def __init__(self, balance):
#         self.balance = balance

#     def withdraw(self, amount):

#         try:

#             if amount <= 0:
#                 raise ValueError("Amount must be positive")

#             if amount > self.balance:
#                 raise InsufficientBalanceError(
#                     "Insufficient balance"
#                 )

#             self.balance -= amount

#         except (ValueError, InsufficientBalanceError) as e:
#             print("Error:", e)

#         else:
#             print("Withdrawal successful!")

#         finally:
#             print("Transaction completed")

#         print("Remaining Balance:", self.balance)

# account = Bank(5000)

# account.withdraw(2000)
# account.withdraw(6000)
# account.withdraw(-100)




# ///////////////////////////////////////////////////////////////////////////////////////



# 11. jab hamara kaam try mei ho ja raha hai toh else ki jarurat hi kya padi?

# Actually, else mandatory nahi hai. Hum try ke andar bhi successful execution wala code likh sakte hain.

# Lekin Python mein else dene ka ek important reason hai: Code ko clearly separate karna ki kaunsa code 
# exception-prone hai aur kaunsa code sirf successful execution ke baad chalna chahiye.


# 1. without else
# try:
#     a = 10
#     b = 2

#     result = a / b

#     print("Result:", result)
#     print("Calculation completed")

# except ZeroDivisionError:
#     print("Cannot divide by zero")

# Ye bilkul sahi hai.




# 2. With else

# try:
#     a = 10
#     b = 2

#     result = a / b

# except ZeroDivisionError:
#     print("Cannot divide by zero")

# else:
#     print("Result:", result)
#     print("Calculation completed")


# Output dono ka same hoga:
# Result: 5.0
# Calculation completed



# 3. Toh else ka actual benefit kya hai?

# Ek example dekho:

# try:
#     num = int(input("Enter number: "))

# except ValueError:
#     print("Invalid input")

# else:
#     result = num * 2
#     print("Result:", result)


# Yahan humne do different responsibilities separate kar di:
# - try: Sirf input ko integer mein convert karna.
# - except: Input invalid hone par error handle karna.
# - else: Input successfully convert hone ke baad calculation karna.
# Ek important difference:

# Agar hum result = num * 2 ko try ke andar rakhte hain aur usmein koi ValueError aata hai, toh woh bhi same except block se catch ho sakta hai.

# Lekin else mein likhne par uska exception usi try ke except se catch nahi hoga.



# ////////////////////////////////////////////////////////////////////////////////////////



# 12. 
# Interview Question
# If interviewer asks: "Why do we use else in exception handling?"

# You can answer:

# "We use the else block to execute code only when no exception occurs in the try block. 
# It also helps us keep exception-prone code separate from normal business logic."

# Remember: else optional hai, but clean code aur better exception handling ke liye useful hai.




# ///////////////////////////////////////////////////////////////////////////////////////////////////////////////////


# 13. Custom Exception with Constructor (__init__)
# Hum apni exception class mein constructor bana sakte hain.

# class InvalidAgeError(Exception):

#     def __init__(self, age, message):
#         self.age = age
#         self.message = message
#         super().__init__(message)

# try:
#     raise InvalidAgeError(15, "Age is not valid")

# except InvalidAgeError as e:
#     print(e.age)
#     print(e.message)





# ////////////////////////////////////////////////////////////////////////////////////////////////



# 14. Custom Exception with Extra Data
# Suppose user login kar raha hai. Humein error ke saath username bhi store karna hai.

# class LoginError(Exception):

#     def __init__(self, username, reason):
#         self.username = username
#         self.reason = reason

#         super().__init__(
#             f"Login failed for {username}: {reason}"
#         )

# try:
#     raise LoginError("krish123", "Invalid password")

# except LoginError as e:
#     print(e)
#     print("Username:", e.username)
#     print("Reason:", e.reason)




# /////////////////////////////////////////////////////////////////////////////////////////////

# 15. Custom Exception with __str__()
# Hum decide kar sakte hain ki exception object print karne par kya output aana chahiye.


# class InsufficientBalanceError(Exception):

#     def __init__(self, balance, amount):
#         self.balance = balance
#         self.amount = amount

#     def __str__(self):
#         return (
#             f"Balance: {self.balance}, "
#             f"Requested: {self.amount}"
#         )

# try:
#     raise InsufficientBalanceError(1000, 5000)

# except InsufficientBalanceError as e:
#     print(e)

# O/P:- Balance: 1000, Requested: 5000



# ///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# 16.Re-raise an Exception
# kabhi-kabhi hum exception ko catch karte hain, log karte hain, aur phir usi exception ko dobara raise kar dete hain.


# try:
#     num = int("Hello")

# except ValueError as e:
#     print("Error logged:", e)

#     raise



# /////////////////////////////////////////////////////////////////////////////////////////////////////////////////


# 17. Exception Chaining
# Ek exception ke andar doosra exception connect kar sakte hain using raise ... from ....


# class DatabaseError(Exception):
#     pass


# try:
#     try:
#         num = int("Hello")

#     except ValueError as e:
#         raise DatabaseError("Database operation failed") from e

# except DatabaseError as e:
#     print(e)
#     print("Original error:", e.__cause__)



# ///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# 18.

# _____________________________________________________________________________
# |       Concept              |    	Purpose                                |
# |----------------------------------------------------------------------------|
# |    Custom message	       |    Apna error message                         |
# |     init__()               |    Custom attributes                          |
# |    Inheritance	           |    Parent-child exceptions                    |
# |    Multiple exceptions     |	Different error types                      |
# |    __str__()	           |    Custom print representation                |
# |    raise	               |    Exception generate karna                   |
# |    Re-raise                |	Existing exception dobara throw karna      |
# |    Exception chaining	   |    Original error preserve karna              |
# |----------------------------------------------------------------------------|




# /////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# 19. practice task

# Build a Student Registration System using Custom Exceptions.

# Requirements:
# 1. StudentError naam ki parent exception banao.
# 2. InvalidAgeError child exception banao.
# 3. InvalidMarksError child exception banao.
# 4. Age 18 se kam hai toh InvalidAgeError raise karo.
# 5. Marks 0 se kam ya 100 se zyada hain toh InvalidMarksError raise karo.
# 6. Dono exceptions mein student name aur error message store karo.


# Example:
# register_student("Krish", 16, 85)

# Expected output:
# Registration Failed
# Student: Krish
# Reason: Age must be 18 or above