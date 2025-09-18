# setsadt.py
class SetADT:
    def __init__(self, elements=None):
        if elements is None:
            self.items = set()
        else:
            self.items = set(elements)

    def add(self, item):
        self.items.add(item)

    def remove(self, item):
        if item in self.items:
            self.items.remove(item)

    def union(self, other_set):
        return SetADT(self.items.union(other_set.items))

    def intersection(self, other_set):
        return SetADT(self.items.intersection(other_set.items))

    def difference(self, other_set):
        return SetADT(self.items.difference(other_set.items))

    def get_items(self):
        return list(self.items)

    def __str__(self):
        return str(self.get_items())