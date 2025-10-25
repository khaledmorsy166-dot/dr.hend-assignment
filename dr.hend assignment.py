# proplem 1
products = ["  LAPTOP ", "phone  ", "  Tablet", "CAMERA  "]
cleandata = lambda product : product.strip().title()
result = list(map(cleandata ,products))
print(result)
print("=" *40)
# Problem 2
celsius = [0, 10, 20, 30, 40] 
Fahrenheit = list(map(lambda x : x * (9/5) + 32.0 , celsius))
print(Fahrenheit)
print("=" *40)
# Problem 3
nums = [1, 2, 3, 4, 5]
resultNums = list(map(lambda x : (x ** 2) + 10 , nums))
print(resultNums)
print("=" *40)
# problem 4
words = ["python", "lambda", "programming", "map", "function"] 
firstandlast = lambda w : (w[0], w[-1])
result = list(map(firstandlast, words))
print(result)
print("=" *40)
#problem 5
marks = [[45, 80, 70], [90, 60, 100], [88, 76, 92]]
result = list(map(lambda row: list(map(lambda x: round(x * 1.05), row)), marks))
print( result)
print("=" *40)
#Problem 6
nums = [10, 20, 30, 40, 50]
minValue = min(nums)
maxValue = max(nums)
normalized = list(map(lambda num : (num - minValue) / (maxValue - minValue) , nums))
print(normalized)
print("=" *40)
#Problem 7
sentences = ["The quick brown fox" , "Jumps over the lazy dog" , "Python is fun"]
wordsLength = list(map(lambda sentence : list(map(lambda word : len(word) , sentence.split())), sentences))
print(wordsLength)