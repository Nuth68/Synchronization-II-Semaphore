from threading import Semaphore
import time
import threading

a = Semaphore(1)
b = Semaphore(0)
c = Semaphore(0)

def Process1():
    global a, b
    while True:
        a.acquire()
        print("H")
        print("E")
        b.release()
        b.release()
        time.sleep(1)

def Process2():
    global b, c
    while True:
        b.acquire()
        print("L")
        c.release()
     
def Process3():
    global b, c
    while True:
        c.acquire()
        c.acquire()
        print("O")
        c.release()
      
t1 = threading.Thread(target=Process1, daemon=True)
t2 = threading.Thread(target=Process2, daemon=True)
t3 = threading.Thread(target=Process3, daemon=True)

t1.start()
t2.start()
t3.start()
