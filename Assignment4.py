#Exercise 4: Phone Contact Deduplicator
contacts = [
    "Tunde",
    "Mary",
    "John",
    "David",
    "Grace",
    "tunde ",
    "MARY",
    "Peter",
    "Sarah",
    "john",
    "Daniel",
    "Blessing",
    "David ",
    "Samuel",
    "grace"
]

clean_contacts = []
duplicates = []
seen = set()

for contact in contacts:

    cleaned_name = contact.strip().lower()

    if cleaned_name in seen:
        duplicates.append(cleaned_name)

    else:
        seen.add(cleaned_name)
        clean_contacts.append(cleaned_name)

print("Clean Contacts")
for name in clean_contacts:
    print(name)

print("\nDuplicates")
for name in duplicates:
    print(name)