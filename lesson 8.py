# print("hi")

# import tkinter as tk

# window = tk.Tk()
# window.geometry("400x200")
# window.resizable(10,10)
# tk.Label(window, text="First Name").grid(row=0)
# tk.Label(window, text="Last Name").grid(row=1)

# e1 = tk.Entry(window)
# e2 = tk.Entry(window)

# e1.grid(row=0, column=1)
# e2.grid(row=1, column=1)

# e1.insert(0, "John")
# e2.insert(0, "Doe")



# def show_entry():
#     print("First Name:{}\n Last Name:{}".format(e1.get(), e2.get()))
#     tk.Label(window, text=e1.get() + "\n" + e2.get() ).grid(row=3,column=3)

# QButton = tk.Button(window, text='Quit',command=window.quit)
# QButton.grid(row=2, column=0)

# SButton=tk.Button(window,text='Show',command=show_entry)
# SButton.grid(row=2, column=1,sticky=tk.W, pady=4)

# textbox = tk.Text(window, height=12,width=30 )
# textbox.grid(row=5,column=1,sticky=tk.W,pady=4)


# password = tk.StringVar()

# passwordentry = tk.Entry(window,textvariable=password, show='*')
# passwordentry.grid(row=3,column=1,sticky=tk.W,pady=4)



# window.mainloop()



# import phonenumbers

# x = phonenumbers.parse("+442083661177", None)
# print(x)

# y = phonenumbers.parse("020 8366 1177", "GB")
# print(y)

# a = phonenumbers.is_valid_number(x)
# b = phonenumbers.is_valid_number(y)
# print("are these numbers valid :", a,b)
# c = phonenumbers.is_possible_number(x)
# print("is this number possible:",c)

# x = "02083661177"
# print("national format:", x,phonenumbers.PhoneNumberFormat.NATIONAL)
# print("International Format:",x,phonenumbers.PhoneNumberFormat.INTERNATIONAL)

# print("E164 Format:",x,phonenumbers.PhoneNumberFormat.E164)

# from phonenumbers import geocoder , carrier , timezone

# check_num = phonenumbers.parse("0431234567","CH")
# print(geocoder.description_for_number(check_num,"de"))


# my_number = phonenumbers.parse("+40721234567", "RO")
# print(carrier.name_for_number(my_number, "en"))

# gb_number = phonenumbers.parse("+447986123456", "GB")
# print(timezone.time_zones_for_number(gb_number))

# from phonenumbers import geocoder , timezone

# root = tk.Tk()
# root.geometry("400x200")
# root.resizable(10,10)
# root.title("phone number infotmation")

# def printInfo():
  
#     number=phonenumbers.parse(entry1.get())
#     Carrier = carrier.name_for_number(number, 'en')
#     location = geocoder.description_for_number(number, 'en')
#     Timezone = timezone.time_zones_for_number(number)
#     x = phonenumbers.is_valid_number(number)
#     label2 = tk.Label(root, bg='#2a9d8f', text=number)
#     label2.grid(row=3, column =1, sticky= tk.W)


#     label3 = tk.Label(root, bg='#2a9d8f', text="The Network is : " + Carrier)
#     label3.grid(row=4, column=1, sticky= tk.W)

#     label4 = tk.Label(root, bg='#2a9d8f',text="The location of the number is - " + location)
#     label4.grid(row=5, column=1, sticky= tk.W)


#     label5 = tk.Label(root, bg='#2a9d8f', text= Timezone)
#     label5.grid(row=6, column=1, sticky= tk.W)


#     label6 = tk.Label(root,bg='#2a9d8f', text=("Is the number valid?",x))
#     label6.grid(row=7, column=1, sticky= tk.W)



# entry1=tk.Entry(root,width=15)
# entry1.grid(row=0,column=1,sticky=tk.W,pady=20,padx=24)
# button1=tk.Button(root,text="submit",command=printInfo)
# button1.grid(row=0,column=2, sticky=tk.E)

# root.mainloop()

###########################################afternoon########################################

#print("testing for 0 ", 3/0)


# class product(object):
#     def __init__(self,brand,price):
#         self.brand = brand
#         self.price = price

# p = product("apple",1000)
# print(p.brand,p.price,p.discount)# attribute

# x=[1,2,3] #index error
# print("accessing index 5:"x[5])

# fp = open("tset.txt","r")
# if fp:
#     print("file is opened successfully")

# x= 1
# y = 0 

# assert(y !=0,"invalid,denominator cannor be zero")
# print(x/y)


# number = 3
# if number < 0:
#     raise ValueError("invalid number,cannot be negaive")


# try:
#     a = 3
#     b = 0
#     c = a/b
#     print("the result is:",c)
# except:
#     print("error:division by zero is not allowed")



# def divide(x, y):
#     try:

#         result = x // y
#         print("Yeah! Your answer is :", result)

#     except ZeroDivisionError:
#          print("Sorry ! You are dividing by zero ")

# divide(7,0)

# try:
#     a = int(input("Enter value of a:"))
#     b = int(input("Enter value of b:"))
#     c = a/b
#     print("The answer of a divide by b:", c)

# except (ValueError, ZeroDivisionError):
#     print("Please enter a valid value")



# try:
#     a = 10/0
#     print(a)

# except ArithmeticError:
#     print("This statement is raising an arithmetic exception.")

# else:
#     print("Success.")

# try:
#     a = int(input("Enter value of a:"))
#     b = int(input("Enter value of b:"))
#     c = a/b
#     print("The answer of a divide by b:", c)

# except ValueError:
#     print("Please enter an integer value")

# except ZeroDivisionError:
#     print("Can't divide by zero")



try:
    file = open("file.txt", "r")
    data = file.read()

except FileNotFoundError:
    print("File not found")

finally:
    file.close()


