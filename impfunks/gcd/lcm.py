from gcd import euclid_gcd

'''
Very easy then the gcd stuff

predefined formula including gcd

lcm(a,b) = a * b / gcd(a,b)


this comes from the fact that 
lcm(a,b) * gcd(a,b) = a * b

'''

def lcm(a,b):
    return a/euclid_gcd(a,b)*b


