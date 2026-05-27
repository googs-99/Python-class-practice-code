scores_list = []

tokens = input().split()
for token in tokens:
    scores_list.append(int(token))
  
print("Original scores:", end=" ")
for score in scores_list:
    print(score, end=" ")
print()


for val, pos in enumerate(scores_list):
    if scores_list[val] < 0:
        positive = scores_list[val] * -1
        
        
        scores_list.insert(pos, positive)
        scores_list.pop(val)
        


print("Corrected scores:", end=" ")
for score in scores_list:
    print(score, end=" ")
print()