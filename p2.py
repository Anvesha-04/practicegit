def count_vowels(text):
    ele="aeiou"
    count=0
    for n in text:
        if n in ele:
            count+=1
    return count
print(count_vowels(input("enter the text:")))
