def gcd(x, y):
    if x < y:
        small = x
        big = y
    else:
        small = y
        big = x
    if big%small == 0:
        print("GCD IS", small)
    else:
        gcd(big%small, small)
