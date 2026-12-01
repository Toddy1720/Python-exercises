#primes up to 50: use nested loops to build a list of all prime numbers from 2 to 50
#A prime number is divisible by 1 and itself only without a fraction

#make an empty list to store prime numbers
primes=[]
for n in range(2, 51):
    for d in range(2, int(n**.5) + 1):
      if n % d ==0:
        break
    else:
      primes.append(n)
print(primes)