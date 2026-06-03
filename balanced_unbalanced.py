from stack import Stack

def check_balanced_unbalanced(brackets: str):
    stack = Stack([])
    pairs = {'(' : ')',
             '[' : ']',
             '{' : '}'}
    
    opening_brackets = '([{'
    closing_brackets = ')]}'

    for bracket in brackets:
        if bracket in opening_brackets:
            stack.push(bracket)
        elif bracket in closing_brackets:
            if stack.is_empty():
                return "Несбалансированно"
            if pairs[stack.pop()] != bracket:
                return "Несбалансированно"
    if stack.is_empty():
        return "Сбалансированно"
    else:
        return "Несбалансированно"


if __name__ == '__main__':
    balanced_brackets1 = "(((([{}]))))"
    balanced_brackets2 = "[([])((([[[]]])))]{()}"
    balanced_brackets3 = "{{[()]}}"

    unbalanced_brackets1 = "}{}"
    unbalanced_brackets2 = "{{[(])]}}"
    unbalanced_brackets3 = "[[{())}]"

    print(check_balanced_unbalanced(balanced_brackets1))
    print(check_balanced_unbalanced(balanced_brackets2))
    print(check_balanced_unbalanced(balanced_brackets3))

    print(check_balanced_unbalanced(unbalanced_brackets1))
    print(check_balanced_unbalanced(unbalanced_brackets2))
    print(check_balanced_unbalanced(unbalanced_brackets3))