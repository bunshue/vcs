# def 宣告函式  def functionName(variable)
def z(x, y):
    print(x + y)
    print(x - y)
    print(x * y)
    print(x / y)


x = int(input())
y = int(input())
z(x, y)


def v(a):
    b = a**2
    return b


a = int(input())
v(a)
print(v(a))
