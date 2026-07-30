myStr = "Global Variable"
a = 20

def func():
    myStr = "Local variable"
    print(a)
    print(myStr)

func()
print(myStr)