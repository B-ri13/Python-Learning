# Print out every prime number between 1 and 1000.
#
#
#
for num in range(2, 1001):
    is_prime = True 

    for div in range(2, num):
        if num % div == 0:
            is_prime = False 
            break
        
    if is_prime:
        print(num)