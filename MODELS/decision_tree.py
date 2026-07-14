from sklearn.tree import DecisionTreeClassifier

X=[
	[7,2], #apple
	[8,3], #apple
	[9,8], #orange
	[10,9] #orange
]
#0 - Apple, 1- orrange
y=[0,0,1,1]

model = DecisionTreeClassifier()
model.fit(X,y)

size=float(input("Enter the size in cms: "))
shade=float(input("Enter the shade (1-10): "))
prediction=model.predict([[size,shade]])[0]

if prediction==0:
	print("This is likely an apple")
else:
	print("Tjis is likely an orange")