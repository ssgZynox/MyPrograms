#factors of a Number
import math

start = 1
end = int(input("Enter a number: "))
new_stop = int(math.sqrt(end)) + 1
factor_count = 0
while start <= end:
    if end % start == 0:
        dividend = end // start
        if start != dividend:
            factor_count += 2
        else:
             factor_count += 1
        start += 1
     if end % start == 0:
        
         print(f"{end} has a factor of {start}")
     factor_count += 1
print(f"{end} has {factor_count} factors.")

if factor_count == 2:
    print(f"{end} is a prime number")

else:
    print(f"{end} is a odd number")
   

