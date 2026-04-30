import Coffe_fetcher
data = Coffe_fetcher.get_coffee_data()
print(data[0]['title'])
print(data[0]['description'])