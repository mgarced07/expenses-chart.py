import matplotlib.pyplot as plt


categories = ['Groceries', 'Utilities', 'Transportation','Dining Out','Entertainment']
amount = [500, 300, 200, 400, 250] 

colors = ['blue', 'pink', 'purple', 'red', 'orange']

plt.figure(figsize=(8,5))

plt.barh(categories, amount, color=colors, height=0.6)

plt.xlabel('Amount Spent')
plt.xlabel('Exepense Categoties')
plt.title('Monthly Expenses Distribution')

plt.tight_layout()
plt.show()