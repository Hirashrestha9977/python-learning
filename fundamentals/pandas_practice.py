import pandas as pd

# family = pd.DataFrame({'myname':['hira',30], 'mywife': ['nabina', 29]}, index= ['name', 'age'])

# print(family.T)

# one_series_list = [1,2,3,4,5]
# series_name = ['first','second','third','fourth','fifth']
# one_series = pd.Series(one_series_list, index = series_name, name = 'number_system')


# print(one_series)

wine_review = pd.read_csv('datas/winemag-data-130k-v2.csv')

# wine_review_head = wine_review.head(10)
# print(wine_review_head["country"][9])
# print(wine_review_head('country'))

# first_index = wine_review.iloc[[:],'point']
# print(first_index)

# my_review = wine_review.loc[(wine_review.country == 'Italy') | (wine_review.points >= 90)]
# my_review = wine_review.loc[wine_review.country.isin(['Italy', 'france'])] #my_review[['country','points']]
# print(my_review) 

wine_review['critic'] = 'everyone'
wine_review['index_backwards'] = range(len(wine_review), 0, -1)

print(wine_review.head(10))