class Token:

    def __init__(self, type, value=None, extra=None):
        self.type = type
        self.value = value
        self.extra = extra

    def __repr__(self):
        return f"Token({self.type}, {self.value}, {self.extra})"