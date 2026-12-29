number = int(input("Enter your number: "))
is_prime = number > 1  # Automatically False if <= 1, True if > 1

for divisor in range(2, number):
  if number % divisor == 0:
    is_prime = False
    break

if is_prime:
  print(number, "is prime.")
else:
  print(number, "is not prime.")
