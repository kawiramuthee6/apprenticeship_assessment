# Write a function that returns the second-largest number in a given list of integers.
#  (Provide your code and a short explanation of your approach.)

list1 = []  # Creates an empty list to store numbers.
num = int(input("Enter number of elements : ")) #Asks user how many numbers they want to enter and converts it to integer.
for n in range(num): # Loops 'num' times to get user input.
    ele = int(input("Enter element : ")) #Asks user to enter a number and converts it to integer.
    list1.append(ele)  #Adds the entered number to the list.
print("Largest element is:", max(list1)) #Finds and prints the biggest number in the list.
list1.sort(reverse=True) #Sorts the list from largest to smallest.

#Prints the second number in the sorted list (which is second largest), or None if list has only 1 element.
print("Second largest number in the list:", list1[1] if len(list1) > 1 else None)