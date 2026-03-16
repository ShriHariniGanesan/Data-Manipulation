import pandas as pd
import numpy as np
#load the data
train  = pd.read_csv("train.csv")
test = pd.read_csv("test.csv")

#display information about train dataset
train.info()

#first 5 rows of data
print(train.head())

#Handling NaN values
#check missing values in train and test data
nan_train=train.shape[0]-train.dropna().shape[0]
nan_test=test.shape[0]-test.dropna().shape[0]
print("%d rows has missing values in train data"%nan_train)
print("%d rows has missing values in test data"%nan_test)

print(train.isnull().sum())#display the rows and count
print(train.isnull().sum().sum())#display total count from entire dataset

#input missing values with their respective data
#workclass
train['workclass'].value_counts(sort=True)
train['workclass'] = train['workclass'].fillna('Private')

#Occupation
train['occupation'].value_counts(sort=True)
train['occupation']=train['occupation'].fillna('Prof-specialty')

#Native Country
train['native.country'].value_counts(sort=True)
train['native.country']=train['native.country'].fillna('United-States')

#after modifying, check if there is any more null values
print(train.isnull().sum())


#find unique values of all categorical data col
cat = train.select_dtypes(include=['O'])
print(cat.apply(pd.Series.nunique))#use apply() function and check in every column individually, make sure to look into all cases more fexible
print(cat.nunique())#use built-in method and is faster in execution

#check proportion of target variable
proportion=train.target.value_counts()/train.shape[0]
print(proportion)

#from the op -> we have 75% and 25% split
#Create a Contigency table for all columns and their propostion value for 2 targets i.e >=50k and <50k
contigency_table=pd.crosstab(train.education, train.target,margins=True)/train.shape[0]
print(contigency_table)

#summarizing the table op:
#We see that out of 75% people with <=50K salary, 27% people are high school graduates and so on


#to start with Machine learning we have to use scikit and convert categorical values into numeric
#load sklearn and encode all object type variables
from sklearn import preprocessing

for x in train.columns:
    if train[x].dtype == 'object':
        lbl = preprocessing.LabelEncoder()
        lbl.fit(list(train[x].values))
        train[x] = lbl.transform(list(train[x].values))

print(train.head())

#<50K = 0 and >50K = 1
print(train.target.value_counts())

#Build a Random forest model
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score
from sklearn.metrics import accuracy_score

y = train['target']
del train['target']

X = train
#split the train and tes size to 70% and 30%
X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.3,random_state=1,stratify=y)

#train the RF classifier
clf = RandomForestClassifier(n_estimators = 500, max_depth = 6)
clf.fit(X_train,y_train)

RandomForestClassifier(bootstrap=True, class_weight=None, criterion='gini',
                max_depth=6, max_features='sqrt', max_leaf_nodes=None,
                min_impurity_decrease=1e-07, min_samples_leaf=1,
                min_samples_split=2, min_weight_fraction_leaf=0.0,
                n_estimators=500, n_jobs=1, oob_score=False, random_state=None,
                verbose=0, warm_start=False)

clf.predict(X_test)
#make prediction and check model's accuracy
prediction = clf.predict(X_test)
acc =  accuracy_score(np.array(y_test),prediction)
print ('The accuracy of Random Forest is {}'.format(acc))

# our algorithm has given the accuracy of 85%