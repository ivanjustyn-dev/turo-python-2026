

file = open("C:/Users/ivan-pc/Desktop/python/day5/file_example/test.txt")
lines = file.readlines()


for line in lines:
    print(line)

file.close()