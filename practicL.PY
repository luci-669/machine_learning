PARENT = {
    ("Anas", "Tanmay"), ("Anas", "Tulsi"),
    ("Tanmay", "Jignesh"), ("Tanmay", "Sam"),
    ("Tulsi", "Raj"), ("Tulsi", "Mia"),
    ("Jignesh", "Leo"),
}
MALE = {"Anas", "Tanmay", "Jignesh", "Sam", "Raj", "Leo"}
PEOPLE = {p for pair in PARENT for p in pair}

def male(x):
    return x in MALE

def parent(p,c):
    return (p,c) in PARENT

def sibling(x,y):
    return x != y and any(parent(p,x) and parent(p,y) for p in PEOPLE )

def cousin(x,y):
    return x!=y and any(parent(p,x) and parent(q,y) and sibling(p,q) for p in PEOPLE for q in PEOPLE) 
def brother(x, y):
    """x is male and a sibling of y."""
    return male(x) and sibling(x, y)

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
        ("brother", brother, "Jignesh", "Sam"),
        ("brother", brother, "Jignesh", "Raj"),
        ("cousin", cousin, "Jignesh", "Raj"),
        ("cousin", cousin, "Jignesh", "Sam"),
        ("grandson", grandson, "Jignesh", "Anas"),
        ("grandson", grandson, "Leo", "Anas"),
        ("descendent", descendent, "Leo", "Anas"),
        ("descendent", descendent, "Anas", "Leo"),
    ]
    for name, fn, a, b in tests:
        print(f"{name}({a}, {b}) = {fn(a, b)}")

    print("\nAll cousin pairs:",
          sorted((a, b) for a in PEOPLE for b in PEOPLE if cousin(a, b)))
