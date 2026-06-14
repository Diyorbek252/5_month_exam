class Iterate_Even_Nums:
    def __init__(self):
        self.counter = 0

    def __iter__(self):
        return self
    
    def __next__(self):
        if self.counter > 1_000_000:
            raise StopIteration
        self.counter += 2
        return self.counter
    
a = Iterate_Even_Nums()
print(next(a))
print(next(a))
print(next(a))
