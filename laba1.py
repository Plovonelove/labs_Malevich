import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler, StandardScaler


#n = int(input("введите номер сторки"))

df = pd.read_csv("train.csv")  

num_col = df.shape[1]
print(num_col)
#____________________________________________________________________________
# Вывод значений, 2 задание  
# вывод первых n
# num_colums = int(input("введите количесвто строк для вывода"))
# print(df.head(num_colums))

print(df)

# _______________________________________________________________________
# поиск количества пропущенных значения в каждом столбце, 3 задание 
for n in range(num_col):
   cab_s = df.iloc[:, n]
   #print(cab_s)
   sum = 0
   for col in cab_s:
     if pd.isna(col):
      sum += 1
   print("Количесво пропцщенных значений в",n,"cтолбце:",sum)
print(df.isnull().sum())
#____________________________________________________________________________
#заполнение пропущенных значений, 4 задание
#мода
for number in range(num_col):
    cab_s = df.iloc[:, number]
    print(cab_s)
    znach = df.iloc[:, number].mode()[0]
    df.iloc[:, number].fillna(znach, inplace=True)
    cab_s = df.iloc[:, number]
    print(cab_s)

#медиана 
for number in range(num_col):
    cab_s = df.iloc[:, number]
    #print(cab_s)
    if pd.api.types.is_numeric_dtype(cab_s):
      znach = df.iloc[:, number].median()
      df.iloc[:, number].fillna(znach, inplace=True)
      cab_s = df.iloc[:, number]
    else:
       znach = df.iloc[:, number].mode()[0]
       df.iloc[:, number].fillna(znach, inplace=True)
       cab_s = df.iloc[:, number]
print(df.isnull().sum())


#сред знач 
for number in range(num_col):
    cab_s = df.iloc[:, number]
    #print(cab_s)
    if pd.api.types.is_numeric_dtype(cab_s):
     znach = df.iloc[:, number].mean()
     df.iloc[:, number].fillna(znach, inplace=True)
     cab_s = df.iloc[:, number]
    else:
       znach = df.iloc[:, number].mode()[0]
       df.iloc[:, number].fillna(znach, inplace=True)
       cab_s = df.iloc[:, number]
print(df.isnull().sum())

   
#____________________________________________________________________________
# Нормализация данных, 5 задание 
scaler = MinMaxScaler()
print(df)
for n in range(num_col):
   column = df.iloc[:, n]
   column_name = df.columns[n]
   if pd.api.types.is_numeric_dtype(column):
    df[[column_name]] = scaler.fit_transform(df[[column_name]])
   
print(df)
#____________________________________________________________________________
# Преобразование данных, 6 задание 

no_numeric_cols_train = df.select_dtypes(exclude=['number']).columns.tolist()
filtered_columns = []
for column in no_numeric_cols_train:
    unique_count = df[column].nunique()
    if unique_count <= 100:
        filtered_columns.append(column)
     
if filtered_columns:
    df = pd.get_dummies(df, columns=filtered_columns, drop_first=True)

df.to_csv("processed_titanic.csv", index=False)