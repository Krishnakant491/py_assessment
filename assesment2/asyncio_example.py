# Multithreading = Multiple workers, each with their own thread.
# Asyncio = One worker managing multiple tasks by switching whenever a task has to wait.

# concurrency & asynchronous programming
# concurrency:- making progress on several tasks in overlapping period "dealing with many things at once"

# asynchronous programming:- current excecution does not wait for an operation to finish.
#                            makes progress with other work while a opertions waits


# asyncio :- python library to write async code (single thread)

# blocking vs non-blocking:- 
# blocking:- makes the program wait until it is finished
# non - blocking: lets the program continue while the work is pending  

# CPU Bound Work VS I/O Bound Work 
# CPU Bound Work:- work that keeps CPU busy computing (usually needs parellism / multiprocessing)
# I/O Bound Work:- Interaction B/W CPU and something outside of CPU(network, disk, database, user)
#                  spends lot of time waiting for external system to responds
#                  usually needs concurrency

# normal function :- Start -> End
# coroutines:- function that can pause/suspend & then resume
#              Start -> Pause -> Resume -> Pause -> Resume -> Finish
#                       (await)            
# (await)  
#              Pause at pre-defined points[cooperative multi-tasking]
#              Benefit of coroutine:- [explict control flow, cooperative, prevent blocking]

# tasks:-

# future:-

# event loop:-





# /////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# normal sequential function
# Synchronus Program
# why this is synchronous? :- Because one we are waiting for one task to finish before starting other
# suppose we are downloading 100 image it takes 100*3=300 seconds because each image is approx taking 3 seconds.

# import time

# def call_api(url):
#     print(f"calling api for image")
#     time.sleep(3)
#     print(f"received api response for --{url} !!!")

# def download_image(name):
#     print("starting download")
#     call_api(f"images.com/download/{name}")
#     print(f"done downloadig --{name}")

# start = time.time()

# download_image("image-1.jpg")
# download_image("image-2.jpg")

# time_taken = time.time() - start

# print(f"Total time taken {time_taken:.2f}")



# ///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# ///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# ///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# ///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# But, in this way that this 3 seconds we are waiting, we could utilize that waiting time to start downloading image two and so on.
# both image 1 and image 2 both could have been in the downloading phase at the same time.
# we did not have to wait for image 1 to finish and then start image 2.
# so this is where our concept of concurrency is going to come into picture.


# start of program---------------------------------------------------------------------------------------------------------------------------------------

# import asyncio
# import time

# async def call_api(url):                                # couroutine
#     # the moment i write async before any function, that function become coroutine. 
#     print(f"calling api for image")
#     time.sleep(3)
#     print(f"received api response for --{url} !!!")

# async def download_image(name):                         # coroutine
#     print("starting download")
#     await call_api(f"images.com/download/{name}")
#     print(f"done downloadig --{name}")

# # we will need some kind of manager or some kind of third party entity which will keep track of this download image 1 and image 2
# # Scheduler/Eventloop
# # Eventloop:- this is the main concept or heart of the asyncio. 
# # this eventloop is doing all the work. 
# # this eventloop is going to manage these things and execute them one by one.





# # download_image("image-1.jpg")            
# # download_image("image-2.jpg") 
# # if I run this code, i cant do this download image. i cant call this function because we dont have have function anymore.
# # what we have is a co-routine.
# # in order to run co-routine i need another co-routine. 
# # i am going to call it in the main function

# async def main():   # i am going to call this is my main function and this is also a co-routine because this is also having a async here 
# #                               i will put all my code in this main coroutine.
#     start = time.time()


#     # download_image("image-1.jpg")      
#     # download_image("image-2.jpg")     
#     # if you look at this download image now, this is a function call. if i run this code, it is not going to execute anything.


#     await download_image("image-1.jpg")                  # coroutine object
#     await download_image("image-2.jpg")                  # coroutine object
#     # since this is not a function....this is co-routine
#     # we have to create co-routine object.---------------------------------------------------------------
#     # how do we execute it?
#     # so, if you want to to execute it, we have to await it.
#     # what is this async means?
#     # async is the word that is allowing us to define a co-routine.
#     # when i say await, after await i have to put something that is awaitable

#     # there is three types of awaitable in python.
#     # the first one is co-routine.
#     # second one is a task.
#     # third one is a future.
#     # these three things come after await.
#     # in this case, we are having a coroutine.


#     # so, what does await really mean here?
#     # await means that..we are telling the event loop that we are going to wait for this coroutine to finish.




#     # coro3 = download_image("image-3.jpg")                  # coroutine object
#     # print(f"here {type(coro1)}")

#     # print(f"here {type(await coro3)}")

#     # print(type( download......))



#     time_taken = time.time() - start

#     print(f"Total time taken {time_taken:.2f}")


# # whenever we are running this main coroutine, it cannot just run on its own. 
# # it has to run in the event loop. 
# # there are different ways of interacting with the event loop.
# # most simplest way is asyncio.run method
# asyncio.run(main())
# # this is how i am running the main coroutine


# end of program --------------------------------------------------------------------------------------------------------------------------------


# ////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# /////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# /////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# /////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


#start of program-----------------------------------------------------------------------------------------


import asyncio
import time

async def call_api(url):                                # couroutine
    # the moment i write async before any function, that function become coroutine. 

    print(f"calling api for image")

    # time.sleep(3)                      
    # # this time.sleep() is the culprit.
    # this is blocking the code.
    # Because when i am doing time.sleep, it is not telling asyncio that i am waiting.
    # it is supposed to tell asyncio that i am waitng.
    # so that these 3 seconds, asyncio will or eventloop will go and do something else.
    # but with time.sleep, it is not doing that.......basically, asyncio will shift control to something else.

    # so usually you will see that whenever we write asynchronius code, there will be some culprit or there will be some blocking code in between
    # that will not allow the event manager or eventloop to switch.


    # so what i am expecting time.sleep to do is that it should talk to the event manager and
    # it should tell the event manager that i am now going to wait for something.
    # and you(eventloop) are free to do something and therefore you are free to do some other work.
    # this is the information that should go to the eventloop.
    # then only this eventloop can shift from one task to another


    # so there has to be some kind of a await.
    # here we are not awaiting anything.
    
    # await time.sleep(3)
    # here we used await before time.sleep but time.sleep is not a coroutine/task/future.
    # so applying await here will not make any sense.
    # we will use asynchronus version of this time.sleep 

    await asyncio.sleep(3)
    # here we used the asynchronous version of time.sleep
    # asyncio.sleep is the coroutine
    # now when i come across this await, this will tell the event loop that i am going to sleep or awaiting for 3 seconds
    # i dont have anything to do for three seconds. you(eventloop) can go ahead and do something else.
    
    
   
    # print(type(time.sleep(3)))    #NoneType
    # print(type(time.sleep))      #builtin function
    # print(type(asyncio.sleep(3)))



    print(f"received api response for --{url} !!!")



async def download_image(name):                         # coroutine
    print("starting download")
    await call_api(f"images.com/download/{name}")
    print(f"done downloadig --{name}")

# we will need some kind of manager or some kind of third party entity which will keep track of this download image 1 and image 2
# Scheduler/Eventloop
# Eventloop:- this is the main concept or heart of the asyncio. 
# this eventloop is doing all the work. 
# this eventloop is going to manage these things and execute them one by one.





# download_image("image-1.jpg")            
# download_image("image-2.jpg") 
# if I run this code, i cant do this download image. i cant call this function because we dont have have function anymore.
# what we have is a co-routine.
# in order to run co-routine i need another co-routine. 
# i am going to call it in the main function

async def main():   # i am going to call this is my main function and this is also a co-routine because this is also having a async here 
#                               i will put all my code in this main coroutine.
    start = time.time()
    


    # download_image("image-1.jpg")      
    # download_image("image-2.jpg")     
    # if you look at this download image now, this is a function call. if i run this code, it is not going to execute anything.
  

    # await download_image("image-1.jpg")                  # coroutine object
    # await download_image("image-2.jpg")                  # coroutine object
    # since this is not a function....this is co-routine
    # we have to create co-routine object.---------------------------------------------------------------
    # how do we execute it?
    # so, if you want to to execute it, we have to await it.
    # what is this async means?
    # async is the word that is allowing us to define a co-routine.
    # when i say await, after await i have to put something that is awaitable

    # there is three types of awaitable in python.
    # the first one is co-routine.
    # second one is a task.
    # third one is a future.
    # these three things come after await.
    # in this case, we are having a coroutine.


    # so, what does await really mean here?
    # await means that..we are telling the event loop that we are going to wait for this coroutine to finish.
     

    coro1 = download_image("image 1")
    coro2 = download_image("image 2")

    await asyncio.gather(coro1, coro2)

    time_taken = time.time() - start

    print(f"Total time taken {time_taken:.2f}")


# whenever we are running this main coroutine, it cannot just run on its own. 
# it has to run in the event loop. 
# there are different ways of interacting with the event loop.
# most simplest way is asyncio.run method
asyncio.run(main())
# this is how i am running the main coroutine

# end of program------------------------------------------------------------------------------------------------------------------------------------------


# /////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# /////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# /////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# /////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
  