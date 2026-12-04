#     This is a file to help me better myself on everything python related
#     To uncomment different lines, highlight them and use cmd + / on mac and ctrl + / on windows
#     I am building everything you see from scratch without looking up answers, but I am following Python Crash Course 3rd edition
# _____________________________________________________________________________________________________________
# list1 = ["Dad", "Alex Hormozi", "Mark Zuckerberg"]

# print("I have found a bigger dinner table everyone!!")

# list1.insert(0, "Jimmy (Mr. Beast)")
# list1.insert(3, "Jensen (Nvidia CEO)")
# list1.append("Joe Bryant")

# print(f"Hello, {list1[0]}, you have been officially invited to my dinner party.")
# print(f"Hello, {list1[1]}, you have been officially invited to my dinner party.")
# print(f"Hello, {list1[2]}, you have been officially invited to my dinner party.")
# print(f"Hello, {list1[3]}, you have been officially invited to my dinner party.")
# print(f"Hello, {list1[4]}, you have been officially invited to my dinner party.")
# print(f"Hello, {list1[5]}, you have been officially invited to my dinner party.")

# print("Unfortunately I can now only invite two people to the event now.")

# l ist1.pop()
# list1.pop()
# list1.pop()
# list1.pop()

# print(f"Hello, {list1[0]}, you are still invited to my dinner.")

# print(f"Hello, {list1[1]}, you are still invited to my dinner")

# del list1[1]
# del list1[0]
# print(list1)

#     This is the second list, where I am learning how to sort.
# list2 = ['Ireland', 'Japan', 'Italy', 'Germany', 'Colorado']

# print(list2)

# list2.sort(reverse=True)
# print(list2)

#     Here I will use the first list.
# print(f"I am inviting {len(list1)} people to dinner.")





# get_list = ['Napkins','Apples','Oranges','Grapes','Peaches']
# length1 = len(get_list)
# print(f"Here is my get list {get_list}")
# \n creates a line break in python
# print(f"This is my list if I were to sort it: \n{sorted(get_list)}")
# print(f"this is it back to normal: \n{get_list}")
# get_list.sort()
# print(f"I like it better sorted: \n{get_list}")
# del get_list[0]
# print(f"I have gotten Apples. Here is the new list: {get_list}")
# get_list.remove("Napkins")
# print(f"I have also gotten napkins. Here is the updated list: {get_list}")
# popped_item = get_list.pop()
# print(f"I have gotten {popped_item}. Here is the new list: {get_list}")
# get_list.reverse()
# print(f"I have decided to get oranges first. Here is the new list: {get_list}")
# get_list.insert(0,"Balloons")
# print(f"I forgot that I need to get balloons. I will add it to my list as a top priority: \n{get_list}")
# get_list.append("Chocolate")
# print(f"I forgot that I also need to get chocolate. I'll add it to the top: \n{get_list}")
# length2 = len(get_list)
# print(f"The original length of my list was {length1} items long. Now it is {length2} items long.")


#     Working with loops

# magicians = ['alice', 'david', 'carolina']
# for magician in magicians:
#     print(f"{magician.title()}, that was a great trick!")

# fav_pizzas = ['pepperoni', 'pepperoni and honey', 'meat lovers']

# for pizza in fav_pizzas:
#     print(f"I like {pizza} pizza.")
# print("Man I REALLY love pizza!")

# animals = ['sheep','goat', 'turkey']
# for animal in animals:
#     print(f"A {animal} is a good farm animal.")
# print(f"All of these animals are farm animals.ashdsjdj")


# sqaures = []
# for value in range(1,11):
#     sqaures.append(value**2)
# print(sqaures)

# # Learning list comprehension
# sqaures = [value**2 for value in range(1,11)]
# print(sqaures)

# print120 = [value for value in range(1,21,2)]
# print(min(print120))
# print(max(print120))
# print(print120)

# cubed =[value**3 for value in range(1,11)]
# print(cubed)

#     Working with slicing
# print(f"The first three items in this list are: \n")
# for num in cubed[:3]:
#     print(num)

# cubed =[value**3 for value in range(1,11)]
# print(cubed)

# print(f"The middle three items in this list are: \n")
# for num in cubed[3:7]:
#     print(num)

#     fav_pizzas = ['pepperoni', 'pepperoni and honey', 'meat lovers']

# for pizza in fav_pizzas:
#     print(f"I like {pizza} pizza.")
# print("Man I REALLY love pizza!")

# friend_pizza = fav_pizzas[:]
# fav_pizzas.append('turkey pizza')
# friend_pizza.append('goat pizza')

# print(fav_pizzas)
# print(friend_pizza)

# tuplefood = ('ham', 'mac', 'chicken', 'steak', 'rib')
# for food in tuplefood:
#     print(food)
#     example of what will throw an error for tuples
# tuplefood[0] = 'crab' will have a TypeError






# alien_color = 'green'

# if alien_color == 'green':
#     print('You just earned five points!')
# if alien_color != 'green':
#     print("Congratulations, you just earned 10 points!")

# alien_color = 'red'

# if alien_color == 'green':
#     print('You just earned five points!')
# elif alien_color == 'yellow':
#     print("Congratulations, you have just earned 10 points!")
# elif alien_color == 'red':
#     print("Congratulations, you have just earned 15 points!")

# age = 50

# if age < 2:
#     print("You are a baby!")
# elif 2 <= age <= 4:
#     print("You are a toddler!")
# elif 4 <= age <= 13:
#     print("You are a kid!")
# elif 13 <= age <= 20:
#     print("You are a teenager!")
# elif 20 <= age <= 65:
#     print("You are an adult!")
# else:
#     print("You are an elder!")





# fav_fruit = ['golden kiwi', 'watermelon', 'banana']

# if 'golden kiwi' in fav_fruit:
#     print("You really like golden kiwi's!")
# if 'pear' in fav_fruit:
#     print("You really like pears!")
# if 'watermelon' in fav_fruit:
#     print("You really like watermelons!")
# if 'Apple' in fav_fruit:
#     print("You really like apples!")
# if 'banana' in fav_fruit:
#     print("You really like bananas!")

# hello_admin = ['xmoore','smnoore','jbryant','wmoore','admin']
#     this will priint out the last else block | hello_admin = []
# if hello_admin:
#     for user in hello_admin:
#         if user == 'admin':
#             print('Hello admin, would you like to see a status report?')
#         else:
#             print(f'Hello {user}, thank you for logging in again.')
# else:
#     print('We need to find some users!')




# current_users = ['xmoore','smoore','jbryant','wmoore','admin']
# new_users = ['xavier','SMOORE','jbryant','wmoore','george']

# if new_users:
#     for new_user in new_users:
#         if new_user.lower() in current_users:
#             print('You will need to enter a new username. This one has already been used.')
#         else:
#             print("You have created your username.")
# else:
#     print('There are no new users.')




# num_list = [1,2,3,4,5,6,7,8,9]
# if num_list:
#     for num in num_list:
#         if num == 1:
#             print('1st')
#         elif num == 2:
#             print('2nd')
#         elif num == 3:
#             print('3rd')
#         elif num == 4:
#             print('4th')
#         elif num == 5:
#             print('5th')
#         elif num == 6:
#             print('6th')
#         elif num == 7:
#             print('7th')
#         elif num == 8:
#             print('8th')
#         elif num == 9:
#             print('9th')
# else:
#     print('This list is empty.')





# dict_person = {'first_name':'Skylar', 'last_name':'Moore', 'Age':'25', 'City':'Beattyville'}
# for key, value in dict_person.items():
#     print(key, value)

# three_river = {'nile':'egypt', 'red':'united states', 'mississippi':'united states'}
# for river, country in three_river.items():
#     print(f"The {river} river runs through the country {country}.")
# for river in three_river.keys():
#     print(river)
# for country in three_river.values():
#     print(country.title())

# favorite_languages = {
#     'skylar' : 'english',
#     'wendi' : 'spanish',
#     'jason' : 'french',
#     'xavier' : 'korean',
#     'joe' : 'mandarin',
# }

# should_take = ['skylar', 'wendi', 'fern', 'jim']
# for name in favorite_languages.keys():
#     if name in should_take:
#         print(f"Thank you {name} for taking the poll.")
#     else:
#         print(f"{name}, please take our poll!")


#     Making a dictionary inside a list and looping through to output a person name and then their information
# people = [
# {'first_name':'Skylar', 'last_name':'Moore', 'Age':'25', 'City':'Beattyville',},
# {'first_name':'Wendi', 'last_name':'Moore', 'Age':'55', 'City':'Beattyville',},
# {'first_name':'Xavier', 'last_name':'Moore', 'Age':'20', 'City':'Beattyville',},
# ]
# for person in people:
#     print(f"Person's name: {person['first_name']}")
#     print(f"This is everything else about this person:\n \tlast name: {person['last_name']} \n \tage: {person['Age']} \n \tcity: {person['City']}")


#     making several dictionaries about pets
# pets = [
#     {'animal':'dog', 'owner name':'john'},
#     {'animal':'cat', 'owner name':'jill'},
#     {'animal':'goat', 'owner name':'peter'},
# ]
# for animal in pets:
#     print(f"Animals type: {animal['animal']}")
#     print(f"This is the animals owner:\n \t {animal['owner name']}")

#     # making a dictionary with a list insdie and looping through it
# fav_places = {
#     'jack': ['japan', 'pikeville', 'beattyville'],
#     'wendi':['hawaii', 'ohio', 'home'],
#     'xavier':['hawaii', 'japan', 'ireland'],
# }
# for person, places in fav_places.items():
#     print(f"This is {person}, their favorite places are:")
#     for place in places:
#         print(f"{place}")

#     making a dictionary that stores peoples favorite numbers using a list
# fav_num = {
#     'skylar':[1, 2, 3],
#     'wendi':[4, 8, 24],
#     'xavier':[7,32,62],
# }
# for name, numbers in fav_num.items():
#     print(f"{name}'s favorite numbers are:")
#     for number in numbers:
#         print(number)

#     making a dictionary of cities that nests another dictionary in the values for facts about that city
# cities = {
#     'Beattyville':{'country':'united states', 'population': 5000, 'fun_fact': 'two stop lights exist in this town'},
#     'Owsley':{'country':'united states', 'population': 3000, 'fun_fact': 'One of Americas poorest towns'},
#     'Richmond':{'country':'united states', 'population': 30000, 'fun_fact': 'I work in this town'},
#     }
# for city, information in cities.items():
#     print(f"\nThis cities name is {city}. Here is some information about it:")
#     population = information['population']
#     country = information['country']
#     fun_fact = information['fun_fact']
#     print(f"The population is {population}.\n The country is in is {country}. \n A fun fact about it is {fun_fact}.")



#   this is me making sure that I can use input the right way
# prompt = "This is the prompt telling you to input a number of your choice."
# answer = input(prompt)
# print(answer)

# car_prompt = "What kind of car would you like to rent? "
# car = input(car_prompt)
# print(f"I'll see if I can find you a {car}.")

# prompt = "How many people are in your dinner group? "
# group_size = input(prompt)
# group_size = int(group_size)
# if group_size > 8:
#     print("Your party will have to wait for a table.")
# else:
#     print("You're table is ready!")

# number_prompt = "Please enter a number to see if it is divisable by ten: "
# number = input(number_prompt)
# number = int(number)
# if number % 10 == 0:
#     print(f"{number} is divisable by ten!")
# else:
#     print(f"{number} is not divisable by ten!")

# toppings = ['pepperoni', 'cheese', 'salami']
# topping = ""
# while topping != "quit":
#     topping = input("Enter and submit your toppings one by one until you are done, then enter quit:")
#     if topping != "quit" and topping in toppings:
#         print(f"{topping} has been added to your pizza!")
#     elif topping not in toppings and topping != "quit":
#         print(f"I'm sorry, we don't have {topping} in our topppings.")
#     else:
#         break




# active = True
# while active:
#     age = input("What is your age?")
#     if age == 'quit':
#         active = False
#     elif int(age) < 3:
#         print("Your ticket is free!")
#     elif 3 <= int(age) <= 12:
#         print("You're ticket is 10 dollars.")
#     else:
#         print("You're ticket is 15 dollars.")



# sandwich_orders = ['italian','meatball','super meat','pastrami']
# finished_sandwiches = []
# print("We are all out of pastrami.")
# while 'pastrami' in sandwich_orders:
#     sandwich_orders.remove('pastrami')
# while sandwich_orders:
#     finished_sandwich = sandwich_orders.pop()
#     print(f"I made your {finished_sandwich} sandwich.")
#     finished_sandwiches.append(finished_sandwich)
# print(f"The finished sandwiches are {finished_sandwiches}.")


# answers = {}
# polling_active = True
# while polling_active:
#     name = input('What is your name?: ')
#     favorite_place = input('What is your dream place to visit?: ')

#     answers[name] = favorite_place
#     repeat = input('Would you like to let anyone else take your poll?')

#     if repeat == 'no':
#         polling_active = False

# for name, favorite_place in answers.items():
#     print(f"{name}'s dream place is {favorite_place}!")

# def display_message():
#     """Telling everyone what I am learning in this chapter."""
#     print("I am learning about functions and how to effectively use them.")

# display_message()



# def favorite_book(title):
#     print(f"My favorite book is {title.title()}.")

# favorite_book('Charlie Bone')



# def make_shirt(display = 'I love python', size = 'large'):
#     print(f"The size of the shirt will be {size}, and will display {display}.")

# make_shirt(size = 'medium')


# def describe_city(city, country = 'USA'):
#     """Talk about your city"""
#     print(f"{city} is in {country}.")

# describe_city('Beattyville', 'Uragwa')

# def city_country(city, country):
#     """Printing a simple sentence"""
#     country_city = f"{city}, {country}"
#     return country_city

# print(city_country('beattyville', 'USA'))

def make_album(artist_name, album_title, make_album = None):
    """a function making an album"""
    artist_info = {'person': artist_name, 'album': album_title}
    if make_album:
        # this creates a key value pair in the dictionary if the variable make_album is True (not-empty)
        artist_info['make_album'] = make_album
    return(artist_info)

while True:
    print("Please enter an artist's name and album.")
    print("Enter q at any time to quit.")

    art_name = input("Artist's name: ")
    if art_name == 'q':
        break

    art_album = input("Artist's album: ")
    if art_album == 'q':
        break
    print(make_album(art_name, art_album))

    



