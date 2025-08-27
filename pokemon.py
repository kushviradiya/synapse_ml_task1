from itertools import combinations
poke_dict = {
    "Pikachu": ["Electric"],
    "Charizard": ["Fire", "Flying"],
    "Lapras": ["Water", "Ice"],
    "Machamp": ["Fighting"],
    "Mewtwo": ["Psychic", "Fighting"],
    "Hoopa": ["Psychic", "Ghost", "Dark"],
    "Lugia": ["Psychic", "Flying", "Water"],
    "Squirtle": ["Water"],
    "Gengar": ["Ghost", "Poison"],
    "Onix": ["Rock", "Ground"]
}
#m = int(input("enter the number of pokemons in your pokedex"))

#for i in range(0,m):
#   name = input("enter pokemon name: ")
#   types = []
#   n = int(input(f"enter number of skills for {name}"))
#   for j in range(0,n):
#       skill = input("enter skill:\n")
#       types.append(skill)
#       poke_dict[name]=types


names = list(poke_dict.keys())
def strongest_team(pokedex, k):

    max_types = 0
    best_teams = []

    for team in combinations(names, k):
        skills = set()
        for name in team:
            skills.update(pokedex[name])
        
        if len(skills) > max_types:
            max_types = len(skills)
            best_teams = [(team, skills)]
        elif len(skills) == max_types:
            best_teams.append((team, skills))
    
    return best_teams


k = int(input("enter the number of pokemons you want to use for battle : "))
if(k > (len(names))):
    print("not enough pokemons")
else:
    print(strongest_team(poke_dict,k),sep=",")