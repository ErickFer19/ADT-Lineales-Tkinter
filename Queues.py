#Colas

class Queue:
    def __init__(self):
        self.items=[]
           
    def Enqueue(self, item):
        self.items.append(item)
           
    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
        return None

    def is_empty(self):
        return len(self.items) == 0

    def get_items(self):
        return self.items.copy()        