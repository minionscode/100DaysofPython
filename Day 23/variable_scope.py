# Local variables
num = 10
def demo():
    # num = 50 # local variable
    global num
    num = 50
demo()
print(num)