# class book:
#     def __init__(self, pages):
#         self.pages = pages

#     def __add__(self, other):
#         print("self =", self.pages)
#         print("other =", other.pages)

#         s = self.pages + other.pages
#         return s


# b1 = book(100)
# b2 = book(200)

# b3 = b1 + b2

# print("Total pages:", b3)



#operator overloading with adding 3 objects
# class book:
#     def __init__(self, pages):
#         self.pages = pages

#     def __add__(self, other):
#         s = self.pages + other.pages
#         return book(s)

# b1 = book(100)
# b2 = book(200)
# b3 = book(300)

# b4 = b1 + b2 + b3

# print("Total pages:", b4.pages)
import csv
f=open("Employee.csv","w",newline="")
w=csv.writer(f)
w.writerow(["Name","Age","Salary"])
f.close()
