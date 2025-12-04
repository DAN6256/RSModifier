
def gcd(a,b):
    
    if b==0:
        return a
    a,b = b, a%b
    return gcd(a,b)

print(gcd(32,18))