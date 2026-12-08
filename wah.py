import numpy as np
from PIL import Image
import pygame
import math

pork=Image.open("jpic.jpg")
cat=Image.open("ttt.png")
cat=cat.resize((pork.width,pork.height))
porkarr=np.array(pork)
win=pygame.display.set_mode((pork.width,pork.height))
cordict={}
run=True

def swap(c1:tuple,c2:tuple):
    #bcheck=(cordict[f"{c1[0]}x{c1[1]}"]["banned"],cordict[f"{c2[0]}x{c2[1]}"]["banned"])
    bcheck=(False,False)
    if True in bcheck:
        pass
    else:
        a=porkarr[c1[1]][c1[0]].copy()
        cordict[f"{c1[0]}x{c1[1]}"]["cord"]=(c2[0],c2[1])
        cordict[f"{c2[0]}x{c2[1]}"]["cord"]=(c1[0],c1[1])
        b=porkarr[c2[1]][c2[0]].copy()
        porkarr[c1[1]][c1[0]]=b
        porkarr[c2[1]][c2[0]]=a

def smartswap(c1:tuple,c2:tuple):
    #C1 HAS to be derived from vl
    actualcord=cordict[f"{c1[0]}x{c1[1]}"]["cord"]
    swap(actualcord,c2)
    cordict[f"{c2[0]}x{c2[1]}"]["banned"]=True

def pixelmove(pixcord:tuple,targetcord:tuple):
    x1,y1=pixcord[0],pixcord[1]
    x2,y2=targetcord[0],targetcord[1]
    v=porkarr[y1][x1]
    x,y=x1,y1
    while True:
        if y>y2:
            y-=1
            swap((x,y+1),(x,y))
        if y<y2:
            y+=1
            swap((x,y-1),(x,y))
        if x>x2:
            x-=1
            swap((x+1,y),(x,y))
        if x<x2:
            x+=1
            swap((x-1,y),(x,y))
        if (x,y)==(x2,y2):
            break
def skey(z):
    return z[0]

def binsearch(val):
    left=0
    right=len(flatlist)-1
    closest=0
    while left<=right:
        mid=(left+right)//2
        if val==flatlist[mid][0]:
            return mid
        if abs(val-flatlist[mid][0])<abs(flatlist[closest][0]-val):
            closest=mid
        if abs(val-flatlist[mid][0])==abs(flatlist[closest][0]-val):
            if flatlist[mid][0]<=flatlist[closest][0]:
                closest=mid
        if flatlist[mid][0]>val:
            right=mid-1
        elif flatlist[mid][0]<val:
            left=mid+1
    return closest

cavg=np.zeros((pork.width,pork.height))
catarr=np.array(cat)

for ay in range(len(catarr)):
    for ax in range(len(catarr[ay])):
        h=catarr[ay][ax].tolist()
        cavg[ay][ax]=(math.dist(h,(0,0,0)))

checkarr=np.zeros((pork.width,pork.height),dtype=list)
for ay in range(len(porkarr)):
    for ax in range(len(porkarr[ay])):
        h=porkarr[ay][ax].tolist()
        checkarr[ay][ax]=(math.dist(h,(0,0,0)),(ax,ay))
        cordict[f"{ax}x{ay}"]={"cord":(ax,ay),"banned":False}

flatcheck=checkarr.flatten()
flatlist:list=flatcheck.tolist()
flatlist.sort(key=skey)


ox,oy=0,0
while run:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
    a=pygame.surfarray.make_surface(np.transpose(porkarr,(1,0,2)))
    win.blit(a,(0,0))
    for i in range(600):
        try:
            a=binsearch(cavg[oy][ox])
            vl=flatlist.pop(a)
            smartswap(vl[1],(ox,oy))
            ox+=1
            if ox>pork.width-1:
                ox=0
                oy+=1
        except IndexError:
            print(ox,oy)
            print(len(flatlist))
    pygame.display.update()

pygame.quit()