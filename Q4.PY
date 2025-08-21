def count_spaces(text):
    text = input("please input a string:")
    spaces = text.count(" ")
    print(f'"{text}" contains {spaces} spaces')

count_spaces("text")