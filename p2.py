def count_vowels(text):
    ele="aeiou"
    count=0
    for i in text:
        if i in ele:
            count+=1
    return count
print(count_vowels(input("enter the text:")))