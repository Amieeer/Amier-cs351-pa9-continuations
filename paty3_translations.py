print("EXAMPLE 1: The 'Summer' Class (State & Method Chaining)")

# ---------------------------------------------------------
# define summer = class
#   field sum
#   method init = proc() {set sum=0 ; self}
#   method add = proc(t) {set sum = +(t,sum) ; self}
#   method show = proc() {display sum ; newline ; self}
# end
#
# !<new summer>init()>add(1)>add(2)>show()>add(7)>show()!>
# Output:
# 3
# 10
# ---------------------------------------------------------

class Summer:
    def __init__(self):
        self.sum = 0
        
    def add(self, t):
        self.sum = t + self.sum
        return self  

    def show(self):
        print(self.sum)
        return self

print("Expected OBJ Output:\n3\n10")
print("Actual Python Output:")    
s = Summer()
s.add(1).add(2).show().add(7).show()


print("EXAMPLE 2: Shapes (Inheritance & Super)")

# define shape = class
#   field name
#   method init = proc() {set name="shape" ; self}
#   method area = proc() 0
#   method show = proc() <self>{ display name ; display .area() }
# end
#
# define rectangle = class extends shape
#   field l
#   field w
#   method init = proc(l,w) {set name="rect" ; set <this>l=l ; set <this>w=w ; self}
#   method area = proc() *(l,w)
# end
#
# define r = .<new rectangle>init(4,5)
# .<r>show()
# Output:
# rect 20
# ---------------------------------------------------------

class Shape:
    def __init__(self):
        self.name = "shape"
    
    def area(self):
        return 0
    
    def show(self):
        print(f"{self.name}: area={self.area()}")
        return self

class Rectangle(Shape):
    def __init__(self, l, w):
        self.name = "rectangle"
        self.l = l
        self.w = w
    
    def area(self):
        return self.l * self.w

print("Expected OBJ Output: rect 20")
print("Actual Python Output:")
r = Rectangle(4, 5)
r.show()

print("Example 3: Recursive List Sum")

# define List = class
#   field head
#   field tail
#   method init = proc(h, t) {set head=h ; set tail=t ; self}
#   method sum = proc()
#     if tail
#     then +(head, .<tail>sum())
#     else head
# end
# 
# define node3 = .<new List>init(3, nil)
# define node2 = .<new List>init(2, node3)
# define node1 = .<new List>init(1, node2)
# .<node1>sum()
# Output:
# 6
# ---------------------------------------------------------

# PYTHON TRANSLATION
class List:
    def __init__(self, head, tail):
        self.head = head
        self.tail = tail
    
    def sum(self):
        if self.tail is not None:
            return self.head + self.tail.sum()
        else:
            return self.head

print("Expected OBJ Output: 6")

node3 = List(3, None)
node2 = List(2, node3)
node1 = List(1, node2)

print(f"Python Output: {node1.sum()}")

l = list()
