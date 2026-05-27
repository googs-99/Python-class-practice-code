import matplotlib.pyplot as plt

# barlabels = ['plate', 'cup', 'napkin', 'razor', 'otherthing1', 'otherthing2']

# barvalues = ["test","mything", "thatthing", "otherthing", "trialstring", "trial string"]
barcolors = ['red','yellow','green','blue', 'orange']
x_axis =
y_axis = 
numbers_i_need = {"plate":0,"cup":0, "napkin":0,"razor": 150, "tuperware":800, "chair":1000, "toy":8} 


plt.title("mytitle")
plt.xlabel("Items")
plt.ylabel("Number of times I used them")
plt.bar(numbers_i_need, color=barcolors)

plt.show()


