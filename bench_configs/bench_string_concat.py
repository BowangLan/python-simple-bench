import random
import string
import io

# String concatenation - three methods
def concat_join(xs):
    return ''.join(xs)

def concat_plus(xs):
    result = ''
    for x in xs:
        result += x
    return result

def concat_stringio(xs):
    buf = io.StringIO()
    for x in xs:
        buf.write(x)
    return buf.getvalue()


def generate_params():
    random.seed(42)
    sizes = [1_000, 10_000, 100_000, 1_000_000]
    for size in sizes:
        # Generate list of random short strings (5-15 chars each)
        yield [
            ''.join(random.choices(string.ascii_letters, k=random.randint(5, 15)))
            for _ in range(size)
        ]

config = {
    "name": "string_concat",
    "params_generator": generate_params,
    "tests": [concat_join, concat_plus, concat_stringio],
}
