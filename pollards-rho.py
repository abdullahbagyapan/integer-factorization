import random
import math


def pollards_rho(n):
    
    if n % 2 == 0:
        return 2

    f = lambda x: (x*x + 1) % n
    
    x = random.randrange(2, n-1)
    y = x
    d = 1

    while d == 1:
        x = f(x)
        y = f(f(y))
        d = math.gcd(abs(x-y), n)

        if d == n:
            return None

    return d



