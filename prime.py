import random
def lehmann(p,t=10):
    if p<2 : return False
    if p in (2,3):  return True
    if p %2 ==0 : return False
    exp = (p-1)//2
    print(exp)
    for _ in range(t):
        a = random.randint(2,p-2)
        result = pow(a,exp,p)
        if result!=1  and result !=(p-1):
            return False
    return True
def rabin_miller(p,t =10):
    if p <2 :return False
    if p in (2,3): return True
    if p % 2 ==0 :return False

    d = p-1
    s=0
    while d%2 ==0:
        d //=2
        s+=1

    for _ in range(t):
        a = random.randint(2,p-2)
        x = pow(a,d,p)
        if x==1 or x ==p-1:
            continue
        composite = True
        for _ in (s-1):
            x = pow(x,2,p)
            if x == p-1:
                composite = True
                break
        if composite:
            return False
    return True
print(lehmann(11131))
print(rabin_miller(11131))