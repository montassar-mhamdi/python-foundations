s = "the cat sat on the mat the cat"

def word_frequency(sentence):
    words = sentence.split()
    freq = {}
    for word in words:
        if word not in freq :
            freq[word] = 1
        else :
            freq[word] += 1
    return freq


print(word_frequency(s))