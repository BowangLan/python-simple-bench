import random

# Membership testing - three methods
def membership_list(data_list, data_set, data_dict, targets):
    return [t for t in targets if t in data_list]

def membership_set(data_list, data_set, data_dict, targets):
    return [t for t in targets if t in data_set]

def membership_dict(data_list, data_set, data_dict, targets):
    return [t for t in targets if t in data_dict]


def generate_params():
    random.seed(42)
    sizes = [1_000, 10_000, 100_000, 1_000_000]
    for size in sizes:
        data_list = [random.randint(-10000, 10000) for _ in range(size)]
        data_set = set(data_list)
        data_dict = dict.fromkeys(data_list)
        targets = [random.randint(-10000, 10000) for _ in range(1000)]
        yield data_list, data_set, data_dict, targets

config = {
    "name": "membership",
    "params_generator": generate_params,
    "tests": [membership_list, membership_set, membership_dict],
}
