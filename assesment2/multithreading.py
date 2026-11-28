# concurrency:- concurrency is about dealing with many things at once
# Parallesim:- Parallesim is about doing many things at once 

# 2 ways to achieve concurreny in python 
# 1. multithreading
# 2. asynchronus programming 





# //////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# without a thread
# what is the problem?


# import time 
# def make_coffee():

#     print("Boiling Water")
#     time.sleep(3.5)

#     print("Adding milk to coffee")
#     time.sleep(1)

#     print("pouring to cup")
#     time.sleep(2)

#     print("Coffee is ready")

# def make_sandwich():
#     print("Started making sandwich")

#     print("putting bread in toaster")
#     time.sleep(1)

#     print("waiting for toast")
#     time.sleep(3)

#     print("Adding butter to bread")
#     time.sleep(1)

#     print("sandwich is ready")


# start = time.time()

# print("waking up")
# time.sleep(1)

# print("Going to kitchen")
# time.sleep(1)

# print("Deciding what to eat")
# time.sleep(1)

# make_coffee()

# make_sandwich()

# print("Washing plates")
# time.sleep(1.5)

# print("washing cups")
# time.sleep(1.5)


# print("both coffee and sandwich are ready")

# print("going to dining table")
# time.sleep(1)

# print("eating breakfast")

# time_taken = time.time() - start
# print("Total time taken ", time_taken)


# is code mein without multithreading main problem hai ki saare tasks ek ke baad ek (sequentially) execute hote hain.
# Matlab jab Python make_coffee() execute kar raha hai, tab tak make_sandwich() start hi nahi hota.




# ////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# creating and starting a thread

# from datetime import datetime
# import threading
# import time 

# def log(message):
#     timeStamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
#     print(f"{timeStamp} | {message}")

# def make_coffee():

#     log("Boiling Water")
#     time.sleep(3.5)

#     log("Adding milk to coffee")
#     time.sleep(1)

#     log("pouring to cup")
#     time.sleep(2)

#     log("Coffee is ready")

# def make_sandwich():
#     log("Started making sandwich")

#     log("putting bread in toaster")
#     time.sleep(1)

#     log("waiting for toast")
#     time.sleep(3)

#     log("Adding butter to bread")
#     time.sleep(1)

#     log("sandwich is ready")
  
# start = time.time()

# log("waking up")
# time.sleep(1)

# log("Going to kitchen")
# time.sleep(1)

# log("Deciding what to eat")
# time.sleep(1)

# # make_coffee()
# coffee_thread = threading.Thread(target=make_coffee)
# coffee_thread.start()

# # make_sandwich()
# sandwich_thread = threading.Thread(target=make_sandwich)
# sandwich_thread.start()


# log("Washing plates")
# time.sleep(1.5)

# log("washing cups")
# time.sleep(1.5)


# log("both coffee and sandwich are ready")

# log("going to dining table")
# time.sleep(1)

# log("eating breakfast")

# time_taken = time.time() - start
# print("Total time taken ", time_taken)

# iss code mein join() nahi lagane se ek important problem aa rahi hai:
#  Main thread ko pata nahi chalega ki coffee aur sandwich banane wale threads complete hue hain ya nahi.

# terminal/output's log:- 
# 19:22:23.605 | both coffee and sandwich are ready
# 19:22:23.605 | going to dining table
# 19:22:24.102 | Adding milk to coffee
# 19:22:24.616 | Adding butter to bread
# 19:22:24.617 | eating breakfast
# Total time taken  7.085240364074707
# 19:22:25.103 | pouring to cup
# 19:22:25.640 | sandwich is ready
# 19:22:27.103 | Coffee is ready
# both coffee and sandwich are ready but still thread coffee and sandwich bana rahi hai.....and many more

# Problem: Main thread apna kaam complete kar raha hai, chahe coffee aur sandwich abhi ready na hue hon.




# /////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# join a thread

# start of program----------------------------------------------------------------------------------------------------

# from datetime import datetime
# import threading
# import time 

# def log(message):
#     timeStamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
#     print(f"{timeStamp} | {message}")

# def make_coffee():
#     log("Boiling Water")
#     time.sleep(3.5)

#     log("Adding milk to coffee")
#     time.sleep(1)

#     log("pouring to cup")
#     time.sleep(2)

#     log("Coffee is ready")

# def make_sandwich():
#     log("Started making sandwich")

#     log("putting bread in toaster")
#     time.sleep(1)

#     log("waiting for toast")
#     time.sleep(3)

#     log("Adding butter to bread")
#     time.sleep(1)

#     log("sandwich is ready")


# start = time.time()

# log("waking up")
# time.sleep(1)

# log("Going to kitchen")
# time.sleep(1)

# log("Deciding what to eat")
# time.sleep(1)


# coffee_thread = threading.Thread(target=make_coffee)      # creating a thread
# coffee_thread.start()                                     # starting a thread


# log("Washing plates")
# time.sleep(1.5)

# sandwich_thread = threading.Thread(target=make_sandwich)  # creating a thread
# sandwich_thread.start()                                   # starting a thread


# log("washing cups")
# time.sleep(1.5)

# coffee_thread.join()       # will make the main thread wait for this to complete
# sandwich_thread.join()     # will make the main thread wait for this to complete


# log("both coffee and sandwich are ready")

# log("going to dining table")
# time.sleep(1)

# log("eating breakfast")

# time_taken = time.time() - start
# print("Total time taken ", time_taken)

# end of program---------------------------------------------------------------------------------------------------

# # join() calling thread ko wait karwata hai jab tak jis thread par join() call kiya hai, woh complete nahi ho jata.





# ///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# # active thread log

# start of program

# from datetime import datetime
# import threading
# import time 

# def log(message):
#     current_thread = threading.current_thread()

#     timeStamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
#     print(f"{timeStamp} | {current_thread.name} | {message} | Active thread{threading.active_count()}")

# def make_coffee():
#     log("Boiling Water")
#     time.sleep(3.5)
#     log("Boiling Water ---> finished!!!!")


#     log("Adding milk to coffee")
#     time.sleep(1)
#     log("Adding milk to coffee ----> finished!!!")


#     log("pouring to cup")
#     time.sleep(2)
#     log("pouring to cup -----> finished!!!!!")

#     log("Coffee is ready")


# def make_sandwich():
#     log("Started making sandwich")

#     log("putting bread in toaster")
#     time.sleep(1)
#     log("putting bread in toaster ----> finished!!!!1")


#     log("waiting for toast")
#     time.sleep(3)
#     log("waiting for toast ---> finished")


#     log("Adding butter to bread")
#     time.sleep(1)
#     log("Adding butter to bread ---> finished!!!!")

#     log("sandwich is ready")


# start = time.time()

# log("waking up")
# time.sleep(1)

# log("Going to kitchen")
# time.sleep(1)

# log("Deciding what to eat")
# time.sleep(1)


# coffee_thread = threading.Thread(target=make_coffee, name="making coffee thread")      # creating a thread
# coffee_thread.start()                          # starting a thread
# print(threading.active_count())


# log("Washing plates")
# time.sleep(1.5)

# sandwich_thread = threading.Thread(target=make_sandwich, name="making sandwich thread")  # creating a thread
# sandwich_thread.start()                                   # starting a thread
# print(threading.active_count())


# log("washing cups")
# time.sleep(1.5)

# coffee_thread.join()               # will make the main thread wait for this to complete
# print(threading.active_count())

# sandwich_thread.join()             # will make the main thread wait for this to complete
# print(threading.active_count())


# log("both coffee and sandwich are ready")

# log("going to dining table")
# time.sleep(1)

# log("eating breakfast")

# time_taken = time.time() - start
# print("Total time taken ", time_taken)


# print(threading.active_count())




# /////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# thread id


# start of program

# from datetime import datetime
# import threading
# import time 

# def log(message):

#     current_thread = threading.current_thread()
#     # print(dir(current_thread))

#     timeStamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
#     print(f"{timeStamp} | {current_thread.name} | {current_thread.ident} | {message} | Active threadv{threading.active_count()}")

# def make_coffee():

#     log("Boiling Water")
#     time.sleep(3.5)
#     log("Boiling Water ---> finished!!!!")


#     log("Adding milk to coffee")
#     time.sleep(1)
#     log("Adding milk to coffee ----> finished!!!")


#     log("pouring to cup")
#     time.sleep(2)
#     log("pouring to cup -----> finished!!!!!")


#     log("Coffee is ready")

# def make_sandwich():
#     log("Started making sandwich")

#     log("putting bread in toaster")
#     time.sleep(1)
#     log("putting bread in toaster ----> finished!!!!1")


#     log("waiting for toast")
#     time.sleep(3)
#     log("waiting for toast ---> finished")


#     log("Adding butter to bread")
#     time.sleep(1)
#     log("Adding butter to bread ---> finished!!!!")


#     log("sandwich is ready")


# start = time.time()

# print(threading.active_count())


# log("waking up")
# time.sleep(1)

# log("Going to kitchen")
# time.sleep(1)

# log("Deciding what to eat")
# time.sleep(1)


# coffee_thread = threading.Thread(target=make_coffee, name="making coffee thread")      # creating a thread
# coffee_thread.start()                                     # starting a thread


# log("Washing plates")
# time.sleep(1.5)

# sandwich_thread = threading.Thread(target=make_sandwich, name="making sandwich thread")  # creating a thread
# sandwich_thread.start()                                   # starting a thread


# log("washing cups")
# time.sleep(1.5)

# coffee_thread.join()       # will make the main thread wait for this to complete
# print(threading.active_count())

# sandwich_thread.join()     # will make the main thread wait for this to complete
# print(threading.active_count())



# log("both coffee and sandwich are ready")

# log("going to dining table")
# time.sleep(1)

# log("eating breakfast")

# time_taken = time.time() - start
# print("Total time taken ", time_taken)


# print(threading.active_count())




# /////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# sequential EMail/SMS sender
# witout using multithread

# strat of program

# import random
# import time 

# def send_email(name):
#     print(f"sending email to : {name}")
#     time.sleep(random.randint(1, 3))
#     print(f"email to {name} sent successfully")

# def send_sms(name):
#     print(f"sending sms to {name}")
#     time.sleep(random.randint(1, 3))
#     print(f"sms selivered to {name}")

# list_of_friends = ["anis", "prathmesh", "vishwanath"]

# start = time.time()


# for friend in list_of_friends:
#     send_email(friend)
#     send_sms(friend)
# time_taken = time.time() - start

# print(f"total time taken: {time_taken:.2f} seconds")




# ////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# Thread Email/SMS
# creating thread using for loop

# start of program------------------------------------------

# import random
# import time
# from datetime import datetime
# import threading

# def log(message):

#     current_thread = threading.current_thread()

#     timeStamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
#     print(f"{timeStamp} | {current_thread.name} | {message} | Active thread{threading.active_count()}")


# def send_email(name):
#     log(f"sending email to : {name}")
#     time.sleep(random.randint(1, 3))
#     log(f"email to {name} sent successfully")

# def send_sms(name):
#     log(f"sending sms to {name}")
#     time.sleep(random.randint(1, 3))
#     log(f"sms selivered to {name}")

# list_of_friends = ["anis", "prathmesh", "vishwanath"]

# start = time.time()

# # create a threads
# # start the threads
# # join my threads

# for friend in list_of_friends:
    # sendEmail_thread = threading.Thread(target=send_email, args=(friend,), name=f"email_{friend}")
    # sendEmail_thread.start()
    # sendSMS_thread = threading.Thread(target=send_sms, args=(friend,), name=f"SMS_{friend}")
    # sendSMS_thread.start()

    
# time_taken = time.time() - start

# print(f"total time taken: {time_taken:.2f} seconds")

# end of program --------------------------------------------------------------------------------------



# //////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# Thread Email/SMS
# creating thread using for loop
# starting and joining using loop

# start of program --------------------------------------------------------------------------------------

# import random
# import time
# from datetime import datetime
# import threading

# def log(message):

#     current_thread = threading.current_thread()

#     timeStamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
#     print(f"{timeStamp} | {current_thread.name} | {message} | Active thread{threading.active_count()}")


# def send_email(name):
#     log(f"sending email to : {name}")
#     time.sleep(random.randint(1, 3))
#     log(f"email to {name} sent successfully")

# def send_sms(name):
#     log(f"sending sms to {name}")
#     time.sleep(random.randint(1, 3))
#     log(f"sms selivered to {name}")

# list_of_friends = ["anis", "prathmesh", "vishwanath"]

# start = time.time()

# # create a threads
# # start the threads
# # join my threads

# thread_list = []

# for friend in list_of_friends:
#     thread_list.append(threading.Thread(target=send_email, args=(friend,), name=f"email_{friend}") )
#     thread_list.append(threading.Thread(target=send_sms, args=(friend,), name=f"SMS_{friend}") )

# for thread in thread_list:
#     thread.start()

# for thread in thread_list:
#     thread.join()   

    
# time_taken = time.time() - start

# print(f"total time taken: {time_taken:.2f} seconds")



# end of program --------------------------------------------------------------------------------------


# //////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# 1. What is Lock?
# Definition: A Lock is a synchronization mechanism that allows only one thread at a time to execute a critical section of code.

# Lock ek taala hai. Agar ek thread kisi shared resource par kaam kar raha hai, toh doosre thread ko wait karna padega.


# 2. What is acquire()?
# Definition: acquire() is used to acquire a lock. If another thread already holds the lock, the calling thread waits until the lock becomes available.

# acquire() lock lagata hai. Agar kisi aur thread ne already lock le rakha hai, toh current thread wait karega.


# 3. What is release()?
# Definition: release() releases the lock, allowing another waiting thread to acquire it.

# release() lock hata deta hai, jisse doosre waiting threads ko execution ka chance milta hai.


# Example 1:- multithreading without using lock
# start of program-------------------------------------------------------------

# import threading
# import time

# balance = 1000

# def withdraw(amount, name):
#     global balance

#     print(f"{name} checking balance: {balance}")

#     if balance >= amount:

#         time.sleep(1)

#         balance -= amount

#         print(f"{name} withdrew: {amount}")
#         print(f"Remaining balance: {balance}")

#     else:
#         print(f"{name}: Insufficient balance")


# t1 = threading.Thread(target=withdraw, args=(700, "Krishna"))
# t2 = threading.Thread(target=withdraw, args=(500, "Anis"))

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# print("Final Balance:", balance)

# end of program-------------------------------------------------------------
# Problem: Race Condition






# Example 2: multithreading With Lock (acquire and release)

# start of program-------------------------------------------------------------
# import threading
# import time

# balance = 1000

# lock = threading.Lock()

# def withdraw(amount, name):
#     global balance

#     print(f"{name} checking balance: {balance}")

#     lock.acquire()

#     if balance >= amount:

#         time.sleep(1)

#         balance -= amount

#         print(f"{name} withdrew: {amount}")
#         print(f"Remaining balance: {balance}")

#     else:
#         print(f"{name}: Insufficient balance")
    
#     lock.release()


# t1 = threading.Thread(target=withdraw, args=(700, "Krishna"))
# t2 = threading.Thread(target=withdraw, args=(500, "Anis"))

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# print("Final Balance:", balance)

# end of program -------------------------------------------------------------------------------------------

# Internally kya hua?
# Step 1: Thread 1
# acquire()
# Lock mil gaya.

# Thread 1 balance check aur withdrawal start karta hai.

# Step 2: Thread 2
# Waiting
# Lock occupied hai.

# Thread 2 balance check  kar sakta, but withdraw nahi kar sakta kyunki woh locked section mein enter nahi kar sakta.

# Step 3: Thread 1
# release()
# Lock free ho gaya.


# Step 4: Thread 2
# acquire()
# Ab lock mil gaya.

# Thread 2 updated balance ₹300 check karta hai aur withdrawal reject ho jata hai.

# /////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////