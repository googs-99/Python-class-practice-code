import math

# word = int(input("please enter the number of words in the sample:"))
# sentence = int(input("please enter the number of sentences in the sample:"))
big_word = int(input("please enter the number of big words:"))
# syllable = int(input("please enter the number of syllables in the sample: "))
# characters = int(input("please enter the number of char in the sample:"))

# 
# 
# gf = (0.4*(word/sentence) + 100*(big_word/word))
# 
# 
# fk = 206.835 - 1.015*(word/sentence) + 84.6 *(syllable/word)
# 
# 
# ARI = (4.71 * (characters/word)) + (0.5*(word/sentence)) - 21.43
# 
# print(ARI)


big_word_rt = math.sqrt(big_word)
thing = round(big_word_rt/10) * 10
thing2 = thing//10
print(thing2 + 3)







