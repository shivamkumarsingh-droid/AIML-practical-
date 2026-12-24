def unify(x, y, substitution=None):

    if substitution is None:
        substitution = {}

    if x == y:
        return substitution

    if isinstance(x, str) and x.islower():
        substitution[x] = y
        return substitution

    if isinstance(y, str) and y.islower():
        substitution[y] = x
        return substitution

    return None


# Knowledge base
facts = {
    "human": ["socrates"]
}

rules = {
    "mortal": "human"
}

person = "socrates"

if person in facts["human"]:
    print(person, "is human")

    if rules["mortal"] == "human":
        print("Therefore,", person, "is mortal")
        print("Theorem Proved")
