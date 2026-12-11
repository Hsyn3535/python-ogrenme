#Creating data

import pandas as pd
pd.DataFrame({"Yes":[50,21], "No":[131,2]})

pd.DataFrame({'Bob': ['I liked it.', 'It was awful.'], 'Sue': ['Pretty good.', 'Bland.']})

pd.DataFrame({'Bob': ['I liked it.', 'It was awful.'], 
              'Sue': ['Pretty good.', 'Bland.']},
             index=['Product A', 'Product B'])


pd.Series([1, 2, 3, 4, 5])

pd.Series([30, 35, 40], index=['2015 Sales', '2016 Sales', '2017 Sales'], name='Product A')


#Reading data files
#CSV açılımı comma-separated values miş

sut_degerleri = pd.read_csv(r"C:\Users\Administrator\Desktop\python-ogrenme\02-pandas\sut.txt",sep=";")

print(sut_degerleri.head())

sut_degerleri = pd.read_csv(r"C:\Users\Administrator\Desktop\python-ogrenme\02-pandas\sut.txt", sep=";", index_col=0)

print(sut_degerleri)


