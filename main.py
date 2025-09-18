# Primero defines todas tus funciones
def addmultiplenumbers(numbers):
    return sum(numbers)

def multiplymultiplenumbers(numbers):
    result = 1
    for num in numbers:
        result *= num
    return result

def isiteven(num):
    if isinstance(num, int):
        return num % 2 == 0
    return False

def isitaninteger(num):
    return isinstance(num, int) or (isinstance(num, float) and num.is_integer())

# Después defines main()
def main():
    print("calculator")
    print(addmultiplenumbers([1, 2, 3]))       
    print(multiplymultiplenumbers([2, 3, 4])) 
    print(isiteven(4))                       
    print(isiteven(3))                       
    print(isitaninteger(3.0))                
    print(isitaninteger(3.5))                 


if __name__ == "__main__":
    main()
