file = open(input("Enter the file name:"),"r")
text = file.read().lower()
words = text.split()

count = {}
for word in words:
    count[word] = count.get(word,0)+1
for word in sorted(count):
    print(word,":",count[word])