# f = open("filename.txt", "r") 
# data = f.read()
# print(data)
# f.close()
# with open("filename.txt", "r"):
#   pass

# context manager
# jab hum with use karte hai to with 2 functions ko call krta hai. ek hota hai __enter__() aur dusra hota hai __exit__(). 

class Mycontext:
    def __enter__(self):
        print("Entered")
        return self
    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Exited")

with Mycontext() as x:
    print(x)

# with -> __enter__() -> processing -> __exit__() -> program finish