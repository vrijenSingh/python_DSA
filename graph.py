from collections import deque
from queue import Queue
from typing import Optional 
import graph_helper 
from graph_helper import Node

zero = Node(0)
one = Node(1)
two = Node(2)
three = Node(3)
four = Node(4)

zero.neighbours = [one, three]
one.neighbours = [zero]
two.neighbours = [zero, three, four]
three.neighbours = [zero, two]
four.neighbours = [two]


print("**************bfsiterative*************")
graph_helper.dfsiterative(zero)

print("**************dfsiterative*************")
graph_helper.dfsiterative(zero)








