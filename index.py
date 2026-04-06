list_of_numbers = list(map(int, input().split(",")))
numbers = sorted(list_of_numbers)
length = len(numbers)
if(length%2==0):
    print((numbers[length//2 - 1] + numbers[length//2] )/2)
else:
    print(numbers[length//2])
    

# finding the median of a list of numbers.
# The median is the middle value when the numbers are sorted.
# If there is an even number of values, the median is the average of the two middle values.