#1 st question
duplicate=[1,2,2,3]
print(set(duplicate))

#2 nd question
def count(numbers):
    even = 0
    odd = 0
    
    for num in numbers:
        if num % 2 == 0:
            even += 1
        else:
            odd += 1
            
    return odd, even

# Your list
list= [1, 2, 3, 4, 5, 6]

# Call the function
odds, evens = count(list)

print(f"Odd numbers: {odds}")
print(f"Even numbers: {evens}")

#3 rd question
list=[0,1,12,0,3,0]
list.sort()
print(list)




