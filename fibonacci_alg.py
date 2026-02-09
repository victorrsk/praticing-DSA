# shows the 20th first numbers of the fibonacci sequence

def fibo():
    prev1 = 0
    prev2 = 1
    for num in range(18):
        prev_sum = prev1 + prev2
        print(prev_sum)
        prev2 = prev1
        prev1 = prev_sum

fibo()
