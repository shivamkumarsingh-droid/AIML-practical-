knowledge = {
    "Bird": ["Animal"],
    "Sparrow": ["Bird"],
    "Parrot": ["Bird"]
}

facts = {"Sparrow", "Parrot"}

rules = {
    "Bird": "CanFly"
}

changed = True

while changed:

    changed = False

    for item in list(facts):

        for relation in knowledge.get(item, []):

            if relation not in facts:
                facts.add(relation)
                changed = True

            if relation in rules:
                result = rules[relation]

                if result not in facts:
                    facts.add(result)
                    changed = True

print("Inferred Knowledge:")

for fact in sorted(facts):
    print(fact)
