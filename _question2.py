votes = []
idvote = None
invalid_voters = []

while True:
    idvote = int(input("Enter a number between 1-100: "))
    if idvote > 1 and idvote < 100:
        votes.append(idvote)
    elif idvote == -999:
        break

votes.sort()
for i in range(len(votes)):
    if votes[i] == votes[i-1]:
        votes[i].append(invalid_voters)
        votes.pop()

print(invalid_voters)
print(votes)
_set_votes = set(votes)
print(_set_votes)
