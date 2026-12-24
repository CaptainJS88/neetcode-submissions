class MinStack:

    def __init__(self):
        self.stack = []
        self.minarr = []
        
    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.minarr == []:
            self.minarr.append(val)
        else:
            if val > self.minarr[-1]:
                self.minarr.append(self.minarr[-1])
            else:
                self.minarr.append(val)

    def pop(self) -> None:
        self.stack.pop()
        self.minarr.pop()
        
    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minarr[-1]
        
