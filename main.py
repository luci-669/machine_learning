"""Family-relation predicates: brother, cousin, grandson, descendent."""

# ---- Facts -----------------------------------------------------------
# parent(p, c) is true when (p, c) is in PARENT
PARENT = {
    ("George", "Tom"), ("George", "Ann"),
    ("Tom", "Jack"), ("Tom", "Sam"),
    ("Ann", "Raj"), ("Ann", "Mia"),
    ("Jack", "Leo"),
}
MALE = {"George", "Tom", "Jack", "Sam", "Raj", "Leo"}
PEOPLE = {p for pair in PARENT for p in pair}


# ---- Base predicates -------------------------------------------------
def male(x):
    return x in MALE


def parent(p, c):
    return (p, c) in PARENT


# ---- Derived predicates ----------------------------------------------
def sibling(x, y):
    """x and y are different people with a common parent."""
    return x != y and any(parent(p, x) and parent(p, y) for p in PEOPLE)


def brother(x, y):
    """x is male and a sibling of y."""
    return male(x) and sibling(x, y)


def cousin(x, y):
    """x != y and a parent of x is a sibling of a parent of y."""
    return x != y and any(
        parent(p, x) and parent(q, y) and sibling(p, q)
        for p in PEOPLE for q in PEOPLE
    )


def grandson(x, y):
    """x is male and y is a parent of some z who is a parent of x."""
    return male(x) and any(parent(y, z) and parent(z, x) for z in PEOPLE)


def descendent(x, y):
    """x is a child of y, or a child of some descendent of y (recursive)."""
    if parent(y, x):
        return True
    return any(parent(z, x) and descendent(z, y) for z in PEOPLE)



if __name__ == "__main__":
    tests = [
        ("brother", brother, "Jack", "Sam"),
        ("brother", brother, "Jack", "Raj"),
        ("cousin", cousin, "Jack", "Raj"),
        ("cousin", cousin, "Jack", "Sam"),
        ("grandson", grandson, "Jack", "George"),
        ("grandson", grandson, "Leo", "George"),
        ("descendent", descendent, "Leo", "George"),
        ("descendent", descendent, "George", "Leo"),
    ]
    for name, fn, a, b in tests:
        print(f"{name}({a}, {b}) = {fn(a, b)}")

    print("\nAll cousin pairs:",
          sorted((a, b) for a in PEOPLE for b in PEOPLE if cousin(a, b)))