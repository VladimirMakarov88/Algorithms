class Stack:
    def __init__(self):
        self.items = []

    def isEmpty(self):
        return len(self.items) == 0

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.isEmpty():
            return self.items.pop()

    def peek(self):
        if not self.isEmpty():
            return self.items[-1]

    def size(self):
        return len(self.items)

def check(string):
    stack = Stack()
    dict_stack_brackets = {
        '(': ')',
        '[': ']',
        '{': '}'
    }

    open_brackets = set(dict_stack_brackets.keys())
    close_brackets = set(dict_stack_brackets.values())

    for char in string:
        if char in open_brackets:
            stack.push(char)
        elif char in close_brackets:
            if stack.isEmpty():
                return False

            last_open = stack.pop()
            if dict_stack_brackets[last_open] != char:
                return False

    return stack.isEmpty()

def main():
    user_input = input('Привет! Введи строку со скобками для проверки: ')
    if check(user_input):
        print('Сбалансировано!')
    else:
        print('Несбалансированно')


if __name__ == '__main__':
    main()