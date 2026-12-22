def factorial(n):
    if n == 0 or n ==1:
        return 1
    else:
        return n*factorial(n-1)
print(factorial(5))
#120

print("-----------------")
def total(n):
    if n == 0:
        return 0
    else:
        return n + total(n-1)

print(total(5))
#15
