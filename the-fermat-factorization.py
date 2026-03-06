import math

def fermat_factor(n):

    x = math.ceil(math.sqrt(n))

    while True:
        y2 = x*x - n
        y = int(math.sqrt(y2))

        if y*y == y2:
            return (x-y, x+y)

        x += 1


print(fermat_factor(13331))