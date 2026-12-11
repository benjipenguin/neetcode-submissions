class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack = []        

    def push(self, val: int) -> None:
        self.stack.append(val)
        if len(self.minStack)!= 0:
            min_value = min(val, self.minStack[-1]) #the min stack shud only be having minimum items, whatever minimum item is it will be appended multiple times
        else:
            min_value = val #or else the first element is added in the first case only
        self.minStack.append(min_value)        

    def pop(self) -> None:
        self.stack.pop()
        self.minStack.pop()        

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minStack[-1]
        
