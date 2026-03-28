#!/usr/bin/env python3
"""Terrain generator — diamond-square with biome assignment."""
import sys, random
def diamond_square(size, roughness=0.5, seed=42):
    random.seed(seed); n=size; grid=[[0.0]*n for _ in range(n)]
    grid[0][0]=grid[0][n-1]=grid[n-1][0]=grid[n-1][n-1]=random.random()
    step=n-1; scale=roughness
    while step>1:
        half=step//2
        for r in range(half,n,step):
            for c in range(half,n,step):
                avg=(grid[r-half][c-half]+grid[r-half][c+half-1]+grid[r+half-1][c-half]+grid[r+half-1][c+half-1])/4
                grid[r][c]=avg+random.uniform(-scale,scale)
        for r in range(0,n,half):
            for c in range((half if r%step==0 else 0),n,step):
                pts=[]; 
                if r>=half: pts.append(grid[r-half][c])
                if r+half<n: pts.append(grid[r+half][c])
                if c>=half: pts.append(grid[r][c-half])
                if c+half<n: pts.append(grid[r][c+half])
                if pts: grid[r][c]=sum(pts)/len(pts)+random.uniform(-scale,scale)
        step=half; scale*=0.5
    return grid
def biome(h):
    if h<0.2: return "~"  # water
    if h<0.3: return "."  # sand
    if h<0.6: return ";"  # grass
    if h<0.75: return "T" # forest
    if h<0.9: return "^"  # mountain
    return "*"  # snow
def cli():
    size=int(sys.argv[1]) if len(sys.argv)>1 else 33
    if size&(size-1)!=0 or size<3: size=33
    grid=diamond_square(size)
    mn=min(min(r) for r in grid); mx=max(max(r) for r in grid); rng=mx-mn or 1
    for row in grid[:30]:
        print("".join(biome((v-mn)/rng) for v in row[:60]))
if __name__=="__main__": cli()
