#test

dictionary = {"name":"Bob", "score": 90 ,
             "name": "Jeb", "score": 75,
             "name": "Kerman", "score": 95,
             "name": "Alice", "score": 60,
             "name" : "Ada" , "score": 72}

score = (90,75,95,60,72)

t = 0
c = 0

for i in score:
    t += i
    c += 1

average = t/c
print("The class average is:",average)

l = min(score)
print("lowest marks is:",l)
ma = max(score)
print("highest marks is:",ma)

c = input("What name do you want to search?")

if c in dictionary["name"]:
    print("Found the name")
else:
    print("Could not find name")
