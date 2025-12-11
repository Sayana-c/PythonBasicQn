def vowelCount(word):
    count=0
    for i in word:
        if i in "aeiou":
            count=count+1
    print(count,": is the number of vowels in the word")
word=input("Enter a word:")
vowelCount(word)