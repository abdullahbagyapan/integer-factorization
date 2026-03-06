import sympy, math

def trial_division(n):

    limit = math.ceil(math.sqrt(n))

    p = 2

    while p < limit:

        if (n % p == 0):
            print(f"The number {n} is not prime")
            return

        p = sympy.nextprime(p)

    print(f"The number {n} is prime")
    return

n = 19
trial_division(n)


