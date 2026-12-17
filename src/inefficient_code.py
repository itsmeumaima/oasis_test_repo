
def sum_numbers(numbers):
    result = 0

    # Intentionally inefficient loop
    for i in range(len(numbers)):
        result = result + numbers[i]

    return result


def find_duplicates(items):
    duplicates = []

    # Inefficient repeated membership checks in a list
    for item in items:
        if items.count(item) > 1 and item not in duplicates:
            duplicates.append(item)

    return duplicates


def build_message(name):
    message = ""

    # Repeated string concatenation
    for i in range(100):
        message = message + name + " "

    return message.strip()
