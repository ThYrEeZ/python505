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
        for c in data:
            if c == "(":
                if 
            if c == "[":
            if c == "{":


BP = BalancedParentheses()
BP.balanced_append("(a[s{da}sd]d)")
