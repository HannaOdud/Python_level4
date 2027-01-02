print("**1****************************************************")
def count_characters(filename):
    with open (filename, "r",encoding="utf-8" ) as file:
       lines = file.readlines()

    count = 0
    for line in lines:      
        for char in line: 
            #if char not in (" ", "\n"):
            if not char.isspace():
                count += 1
    return count
print(count_characters("text.txt"))


print("**test****************************************************")
def word_frequency(filename):
    with open(filename, "r", encoding="utf-8" ) as file:
        text = file.read()

    text = text.lower()
    for ch in '.,!?;:"\'()':
        text = text.replace(ch, "")

    res = {}
    for word in text.split():
        if not word.isdigit():
            res[word] = res.get(word, 0)+1
    return res
print(word_frequency("notes.txt"))

print("**2****************************************************")
def find_longest_word(filename):
    with open(filename, "r", encoding="utf-8" ) as file:
        text = file.read()
    for ch in '.,!?;:"\'()':
        text = text.replace(ch, "")
    longest = ""
    for word in text.split():
        if not text:
            return None
        if len(word) > len(longest):
            longest = word
    return longest
print(find_longest_word("words.txt"))

#Or
def find_longest_word2(filename):
    with open(filename, "r", encoding="utf-8" ) as file:
        text = file.read()
    #replace all unexpected signs 
    for ch in '.,!?;:"\'()':
        text = text.replace(ch,"")
    words = text.split()
    #check if there any word
    if not words:
        return None
    return max(words, key=len)

print(find_longest_word("words.txt"))