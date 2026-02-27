def gener(n):
    for i in range(1, n+1):
        if i % 2 == 0:
            yield i

n = int(input())
lst = gener(n)

print(*lst, sep = ',')

#t the even numbers between 0 and n in comma separated form where n is input from console.