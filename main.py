# def average(a, b, c):
#     d = (a + b + c)/3
#     print(d)

# average(3, 2, 1)

# def greet(name):
#     return f"Hello, {name}"
# # print(greet("Alice"))

# def kya_loge(sabji):
#     return f"mai {sabji} lungi"
# print(kya_loge("kela"))
# print(kya_loge("doodh"))

# def code(pants):
#     return f"konsa waala {pants}"
# print(code(input("pants: ")))

# def sum(a, b, c):
#     sum = a + b + c
#     print(sum)
# sum(3,4,4)

# def values(num):
#     return f"tera number hai {num[::-1]}"
# print(values(input("write your number")))

# a = (int(input("write your number: ")))
# for b in range(1, 11):
#     print(str(a), "*", str(b), "=", str(a*b))

# def value(a, b, c):
#     sum = a + b + c
#     return sum
# o = value(1, 2, 3)
# print(o)

      
# def value(a, b, plus=2):
#     return a+b+plus
# print(value(1,2,10))
# def value(a, b):
#     return a+b
# print(value(a=1, b=3))

# a = lambda x, y: x*y
# x = int(input("write your number here: "))
# for y in range(1, 11):
#    print(a(x, y))

a = lambda x: x*x
x = 3
print(a(x))
