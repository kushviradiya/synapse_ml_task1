
grid = [
    [1,0,0,0,1],
    [1,0,1,1,1],
    [1,1,0,1,1],
    [1,0,1,1,0],
    [0,1,0,1,1]
]

m = 3  
n = len(grid)
k = m // 2   

best_damage = -1
best_center = None
best_destroyed = []


for r in range(n):
    for c in range(n):
        if grid[r][c] == 0:
            continue  

        
        if not (k <= r < n - k and k <= c < n - k):
            continue

        damage = 0
        destroyed_local = []

        
        for rr in range(r - k, r + k + 1):
            for cc in range(c - k, c + k + 1):
                if grid[rr][cc] == 1:
                    damage += 1
                    
                    destroyed_local.append((cc, n - 1 - rr))

        
        if damage > best_damage:
            best_damage = damage
            best_center = (r, c)
            best_destroyed = destroyed_local


if best_center is not None:
    r, c = best_center
    center_coord = (c, n - 1 - r)
    best_destroyed.sort()

    print("Best center:", center_coord)
    print("Damage:", best_damage)
    print("Destroyed islands:", best_destroyed)
else:
    print("No valid bomb center found!")
