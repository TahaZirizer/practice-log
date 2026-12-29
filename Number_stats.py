count = 0
sum = 0
pos_count = 0
while True:
    number = int(input("Enter a number: "))
    if number == 0:
        break
    count += 1
    sum += number
    if number > 0:
        pos_count += 1
if count > 0:
    mean = sum / count
print("Numbers entered:", count)
print("Sum of numbers:", sum)
print("Average of numbers:", mean)
print("Positive count:", pos_count)
