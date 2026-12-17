numbers = [3,1,2,4]

print(sorted(numbers))
print(sorted(numbers,reverse=True))
print(numbers)
numbers.sort()
print(numbers)


words = ["apple" ,"dog" , "Banana"]
words.sort()
print(words)
words.sort(key=len)
print(words)