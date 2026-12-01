#functions

def my_factorial (answer):
    tama = 1 
    for n in range(answer, 0, -1):
        tama *= n 
    return tama

def greet_me (name):
    print(f"Hello {name}!")
    return name

def box (num):
    for i in range(num+1):
        for e in range(num+1):
            if i==0 or e==0 or i==num or e==num:
                print(e, end=" ")
            else:
                print(" ", end="")
         
print()

print("===== my_factorial =====")
print("Output:", my_factorial(5))
print()
print("==== greet_me ===== ")   
print(greet_me("Naya"))
print()
print("===== box =====")
box(5)

print()
