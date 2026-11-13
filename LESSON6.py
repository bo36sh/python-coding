# import os
# print("the current folder of my python code :", os.getcwd())
# print("the posix interface for intercom:", os.name)
# print("print list of files in the folder:", os.listdir())
# print("print list of files in the folder:", os.listdir('/'))
# print("the current process id:", os.getpid())
# #print("creatning a new folder: " , os.mkdir("C:/Users/aws.admin/Documents/python3003/lesson8"))
# print("====maths polt section===")


# import matplotlib.pyplot as plt

# department = ["HR","IT","SALES","FINANCE"]
# employees = [10,25,15,12]

# plt.bar(department,employees,color="red")
# plt.xlabel("department")
# plt.ylabel("number of employees")
# plt.title("employee distributin by department")
# plt.show()

# ages = [22, 25, 30, 30, 31, 34, 35, 36, 40, 41, 42, 45, 46, 50, 51, 52]

# # Create histogram
# plt.hist(ages, bins=5, color='lightgreen', edgecolor='black')

# # Add labels and title
# plt.xlabel('Age Range')
# plt.ylabel('Frequency')
# plt.title('Age Distribution of Employees')

# # Show chart
# plt.show()


# # Sample data
# departments = ['HR', 'IT', 'Sales', 'Finance']
# sizes = [10, 25, 15, 12]
# colors = ['gold', 'skyblue', 'lightgreen', 'lightcoral']

# # Create pie chart
# plt.pie(sizes, labels=departments, colors=colors, autopct='%1.1f%%', startangle=90)

# # Equal aspect ratio ensures pie is drawn as a circle
# plt.axis('equal')
# plt.title('Employee Percentage by Department')

# # Show chart
# plt.show()


# import matplotlib.pyplot as plt

# x = [1, 2, 3, 4, 5]
# y = [2, 4, 6, 8, 10]

# plt.subplot(2, 2, 1)
# plt.bar(x, y)
# plt.title("Bar Chart")
# plt.subplot(2, 2, 2)
# plt.hist(y)
# plt.title("Histogram")


# #PART 2
# plt.subplot(2, 2, 3)
# plt.pie(y, labels=x)
# plt.title("Pie Chart")

# plt.subplot(2, 2, 4)
# plt.plot(x, y, marker='o')
# plt.title("Line Graph")
# plt.tight_layout()
# plt.show()


# import turtle
# screensize = turtle.getscreen()
# Oogway = turtle.Turtle()

# Oogway.right(90)
# Oogway.forward(130)
# Oogway.left(60)
# Oogway.back(100)
# Oogway.color("light green")

# #Oogway.goto(100,100)
# Oogway.fd(100)
# Oogway.rt(90)
# Oogway.fd(100)
# Oogway.rt(90)
# Oogway.fd(100)
# Oogway.rt(90)
# Oogway.fd(100)


# Oogway.circle(60)
# Oogway.dot(60)

# for steps in range(100):
#     for c in ('blue', 'red', 'green'):
#         Oogway.color(c)
#         Oogway.forward(steps)
#         Oogway.right(30)

# for i in range(50):
#     Oogway.forward(50)
#     Oogway.right(144)


# colors = ['red', 'purple', 'blue', 'green', 'darkolivegreen', 'darksalmon']
# t = turtle.Pen()
# turtle.bgcolor('black')
# for x in range(360):
#     t.pencolor(colors[x%6])
#     t.width(x/100 + 1)
#     t.forward(x)
#     t.left(59)



# turtle.mainloop()

###############################afternoon####################

import random

mylist = ["apple", "banana", "cherry"]
print(random.choice(mylist))


from random import choice

classics = [ "Pyramid", "Taj mahal", "China wall", "Colosseum","Machu Picchu"]

print("next year we are goimg to:",choice(classics))


Car= ["Ford", "BMW", "Toyota", "Mercedes-Benz", "Audi", "Puegout", "VW"]

def pick():
    import random
    print(random.choice(Car))

pick()


print("Random float between two nums:", random.uniform(3,10))
print("testing for randrange", random.randrange(0,100,25))
print(random.sample([10, 20, 30, 40, 50,6,5,6], k=2))



from random import choice

places = [ "Abidjan", "Berlin", "Tokyo", "Leeds","Taipea", "Greenland"]

def pickLocation():
   return choice(places)

import re
word = 'Possibility'
m = re.findall('s', word)
print("Number of pattern in the word: ", len(m))
print("The result of the regex matching",m)


str2 = "Hello #Raza!@#$%"
print(re.findall(r'\W', str2))
print("How many non alpha-numeric cxts", len(re.findall(r'\W', str2)))

target_str = "My student number is 223455"
res = re.findall(r"\d", target_str)
print(res)


str1 = "My name is jackson and my salary is 1000$"
print("str1 length: ", len(str1))

result = re.fullmatch(r".{41}", str1)

# print entire match object
print(result)

# print actual match value
print("Match: ", result.group())

str1 = "Emma was born on 12 25"
# Match any character 
print(re.match(r'.', str1)) 

target_string = "Kai is a baseball player born on June 17, 2003"

result = re.search(r'\d{2}', target_string)

print(result.group())


target_string = "The post code is LS18 5HD"

res = re.split(r"\s", target_string)
print("All tokens:", res)



res = re.sub(r"\s", "-", target_string)
print(res)
