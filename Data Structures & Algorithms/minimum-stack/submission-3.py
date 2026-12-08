class MinStack:
    def __init__(self):
        self.count = 0
        self.stack = []
        self.prefix_min_stack = []


    def push(self, val: int) -> None:
        self.stack.append(val)

        if not self.prefix_min_stack:
            self.prefix_min_stack.append(val)
        else:
            if val < self.prefix_min_stack[self.count - 1]:
                self.prefix_min_stack.append(val)
            else:
                self.prefix_min_stack.append(self.prefix_min_stack[self.count - 1])
        
        self.count += 1
        return


    def pop(self) -> None:
        self.stack.pop()
        self.prefix_min_stack.pop()
        self.count -= 1

    def top(self) -> int:
        return self.stack[self.count - 1]
        
    def getMin(self) -> int:
        return self.prefix_min_stack[self.count - 1]
        
