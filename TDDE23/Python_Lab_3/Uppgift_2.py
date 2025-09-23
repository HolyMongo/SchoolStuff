def choose(n, k):
    #n! / (k! * (n - k)!)

    #1000, 800


    #kolla 
    # if k == 0 or k == n:
    #     return 1
    # else:
    #     return choose(n-1, k-1) + choose(n-1, k)
    if k == 1:
        return n
    return (n/k) * choose(n-1, k-1)


print(choose(5, 5))