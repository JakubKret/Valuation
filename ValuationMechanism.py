import pandas as pd
from sklearn.linear_model import LinearRegression

apartmentData = {
    "Area": [30,45,50,60,80],
    "Price": [300000,450000,500000,600000,800000]
}

apartmentData = pd.DataFrame(apartmentData)
print (apartmentData)

X = apartmentData[['Area']]
y = apartmentData['Price']

model = LinearRegression()
model.fit(X.values,y)

valuation = model.predict([[65]])
print(valuation)