import pandas as pd
import numpy as np

data = pd.DataFrame({'Country': ['Russia','Colombia','Chile','Equador','Nigeria'],
                    'Rank':[121,40,100,130,11]})
print(data)

#analyze the data using.describe() gives you an mathematical overview about the data
print(data.describe())

# .info() gives you the information about the data
print(data.info())

# sort the data by values of a column in ascending and not change the original data
sorted=data.sort_values(by=['Rank'],ascending=True,inplace=False)
print(sorted)
# multiple columns
sorted2= data.sort_values(by=['Country','Rank'],ascending=[True,False],inplace=False)
print(sorted2)

#dataset2
data = pd.DataFrame({'k1':['one']*3 + ['two']*4, 'k2':[3,2,1,3,3,4,4]})
print(data)
#sort values
print(data.sort_values(by='k2'))
#remove duplicates
print(data.drop_duplicates())
#remove duplicates based on one columns
print(data.drop_duplicates(subset='k1'))

#dataset3
data = pd.DataFrame({'food': ['bacon', 'pulled pork', 'bacon', 'Pastrami','corned beef', 'Bacon', 'pastrami', 'honey ham','nova lox'],
                 'ounces': [4, 3, 12, 6, 7.5, 8, 3, 5, 6]})
# print(data)

meat_to_animal = {
'bacon': 'pig',
'pulled pork': 'pig',
'pastrami': 'cow',
'corned beef': 'cow',
'honey ham': 'pig',
'nova lox': 'salmon'
}

def meat_2_animal(series):
    if series['food'] == 'bacon':
        return 'pig'
    elif series['food'] == 'pulled pork':
        return 'pig'
    elif series['food'] == 'pastrami':
        return 'cow'
    elif series['food'] == 'corned beef':
        return 'cow'
    elif series['food'] == 'honey ham':
        return 'pig'
    else:
        return 'salmon'


#create a new column and map the dictionary
data['animal'] = data['food'].map(str.lower).map(meat_to_animal)
# print(data)

#dataset4
#Series function from pandas are used to create arrays
data = pd.Series([1., -999., 2., -999., -1000., 3.])

#replace -999 with NaN values
data.replace(-999, np.nan,inplace=True)
print(data)

#We can also replace multiple values at once.
data = pd.Series([1., -999., 2., -999., -1000., 3.])
data.replace([-999,-1000],np.nan,inplace=True)
print(data)

data = pd.DataFrame(np.arange(12).reshape((3, 4)),index=['Ohio', 'Colorado', 'New York'],columns=['one', 'two', 'three', 'four'])

#rename
data.rename(index = str.upper, columns=str.title,inplace=True)
print(data)

#dataset5
ages = [20, 22, 25, 27, 21, 23, 37, 31, 61, 45, 41, 32]
# We'll divide the ages into bins such as 18-25, 26-35,36-60 and 60 and above.

#Understand the output - '(' means the value is included in the bin, '[' means the value is excluded
bins = [18, 25, 35, 60, 100]
cats = pd.cut(ages, bins)
print(cats)
#labels the category output
print(cats.codes)
#gives the count for categories
print(pd.Series(cats).value_counts())

#add label name for categories
bin_names=['Youth','YoungAdult','MiddleAge','Senior']
new_cats=pd.cut(ages,bins,labels=bin_names)
print(pd.Series(new_cats).value_counts())

#dataset6
#create a data frame
data = pd.DataFrame({'group': ['a', 'a', 'a', 'b','b', 'b', 'c', 'c','c'],
                 'ounces': [4, 3, 12, 6, 7.5, 8, 3, 5, 6]})
print(data)

#calculate means of each group
op=data.pivot_table(values='ounces',index='group',aggfunc='mean')
print(op)

#calculate count of each group
op2=data.pivot_table(values='ounces',index='group',aggfunc='count')
print(op2)