import random

# Lookup table vs conditional chains
NAMES_LIST = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine']
NAMES_TUPLE = tuple(NAMES_LIST)
NAMES_DICT = {i: name for i, name in enumerate(NAMES_LIST)}

def number_to_name_if_chain(data):
    results = []
    for n in data:
        if n == 0: results.append('zero')
        elif n == 1: results.append('one')
        elif n == 2: results.append('two')
        elif n == 3: results.append('three')
        elif n == 4: results.append('four')
        elif n == 5: results.append('five')
        elif n == 6: results.append('six')
        elif n == 7: results.append('seven')
        elif n == 8: results.append('eight')
        elif n == 9: results.append('nine')
    return results

def number_to_name_match(data):
    results = []
    for n in data:
        match n:
            case 0: results.append('zero')
            case 1: results.append('one')
            case 2: results.append('two')
            case 3: results.append('three')
            case 4: results.append('four')
            case 5: results.append('five')
            case 6: results.append('six')
            case 7: results.append('seven')
            case 8: results.append('eight')
            case 9: results.append('nine')
    return results

def number_to_name_list(data):
    return [NAMES_LIST[n] for n in data]

def number_to_name_tuple(data):
    return [NAMES_TUPLE[n] for n in data]

def number_to_name_dict(data):
    return [NAMES_DICT[n] for n in data]


def generate_params():
    random.seed(42)
    sizes = [10_000, 100_000, 1_000_000, 10_000_000]
    for size in sizes:
        # Random digits 0-9
        yield [random.randint(0, 9) for _ in range(size)]

config = {
    "name": "lookup_table",
    "params_generator": generate_params,
    "tests": [number_to_name_if_chain, number_to_name_match, number_to_name_list, number_to_name_tuple, number_to_name_dict],
}
