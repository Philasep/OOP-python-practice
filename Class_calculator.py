class Calculator:
    def __init__(self, start_value=0.0):
        self.current = start_value
        self.history = [start_value]

    def add(self, n):
        self.current += n
        self.history.append(self.current)
        return self  

    def subtract(self, n):
        self.current -= n
        self.history.append(self.current)
        return self

    def multiply(self, n):
        self.current *= n
        self.history.append(self.current)
        return self

    def divide(self, n):
        if n == 0:
            return "Error: Div by Zero"
        self.current /= n
        self.history.append(self.current)
        return self

    def clear(self):
        self.current = 0.0
        self.history = [0.0]
        return self

    def get_value(self):
        return int(self.current) if self.current.is_integer() else self.current