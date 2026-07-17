




with open("C:/Users/ivan-pc/Desktop/python/day5/file_example/test.txt","a") as file:
    text = input("what do you want to add to the file?")
    file.writelines("\n"+text)