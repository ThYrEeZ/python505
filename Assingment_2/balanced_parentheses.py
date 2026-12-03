class BalancedParentheses:
    def __init__(self, data=""):
        self.lst = []
        if data is None:
            self.data = ""
        else:
            self.data = data

    def balanced_append(self, data):
        return self.lst.append(data)

    def checker(self, data):
        openers = "([{"
        closer = ")]}"
        for c in data:
            if c == openers:
                
                for x in data:
                    if 


BP = BalancedParentheses()
BP.balanced_append("(a[s{da}sd]d)")
