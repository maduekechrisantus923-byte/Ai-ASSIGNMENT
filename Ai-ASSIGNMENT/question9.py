# Question 9 = Movie Night Negotiator
# Lists of Nollywood movies each friend wants to watch

your_list = [
    "The Wedding Party",
    "King of Boys",
    "Oloture",
    "Citation",
    "Lionheart",
    "Sugar Rush",
    "Merry Men",
    "Chief Daddy"
]

friend_a_list = [
    "The Wedding Party",
    "King of Boys",
    "Oloture",
    "Lionheart",
    "Sugar Rush",
    "30 Days in Atlanta",
    "A Trip to Jamaica",
    "The Figurine"
]

friend_b_list = [
    "The Wedding Party",
    "Oloture",
    "Lionheart",
    "Chief Daddy",
    "30 Days in Atlanta",
    "The Figurine",
    "Half of a Yellow Sun",
    "October 1"
]

# Convert to sets
you = set(your_list)
friend_a = set(friend_a_list)
friend_b = set(friend_b_list)

all_sets = {"You": you, "Friend A": friend_a, "Friend B": friend_b}

# 1. Movies all three agree on
all_agree = you & friend_a & friend_b

# 2. Movies only you want
only_you = you - (friend_a | friend_b)

# 3. Movies exactly two people want (and which two)
movie_count = {}  # movie -> set of people who want it
for movie in you | friend_a | friend_b:
    people = set()
    if movie in you: people.add("You")
    if movie in friend_a: people.add("Friend A")
    if movie in friend_b: people.add("Friend B")
    movie_count[movie] = people

# Filter movies with exactly 2 people
two_people = {movie: people for movie, people in movie_count.items() if len(people) == 2}

# 4. Best compromise pick(s) – ranked by number of people who agree, then alphabetically
# Find maximum count
max_count = max(len(people) for people in movie_count.values()) if movie_count else 0
best_compromise = sorted(
    [movie for movie, people in movie_count.items() if len(people) == max_count],
    key=str.lower
)

# ------ Report ------
print("=" * 50)
print("MOVIE NIGHT NEGOTIATION")
print("=" * 50)
print()

print("Movies all three agree on:")
if all_agree:
    for m in sorted(all_agree, key=str.lower):
        print(f"  - {m}")
else:
    print("  (none)")
print()

print("Movies only you want:")
if only_you:
    for m in sorted(only_you, key=str.lower):
        print(f"  - {m}")
else:
    print("  (none)")
print()

print("Movies only two people want:")
if two_people:
    for movie, people in sorted(two_people.items(), key=lambda x: (min(x[1]), x[0].lower())):
        print(f"  - {movie}   (wanted by {' & '.join(sorted(people))})")
else:
    print("  (none)")
print()

print(f"Best compromise pick(s) (agreed by {max_count} people):")
for m in best_compromise:
    print(f"   {m}")