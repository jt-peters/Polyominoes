def RedelmeiersGhost(OldPolyominoes):
    NewPolyominoes = []
    for (Polyomino, Boundary, Forbidden) in OldPolyominoes:
        BoundaryCopy = copyList(Boundary)
        Forbid = []
        for cell in Boundary:
            (x, y) = cell
            Forbid.append(cell)
            BoundaryCopy.remove(cell)
            AddToBoundary = []
            if (not (x+1, y) in BoundaryCopy) and (not (x+1, y) in Polyomino) and (not (x+1, y) in Forbidden) and (not (x+1, y) in Forbid):
                AddToBoundary.append((x+1, y))
            if (not (x, y+1) in BoundaryCopy) and (not (x, y+1) in Polyomino) and (not (x, y+1) in Forbidden) and (not (x, y+1) in Forbid):
                AddToBoundary.append((x, y+1))
            if (not (x-1, y) in BoundaryCopy) and (not (x-1, y) in Polyomino) and (not (x-1, y) in Forbidden) and (not (x-1, y) in Forbid) and not (y < 1 and x - 1 < 0):
                AddToBoundary.append((x-1, y))
            if (not (x, y-1) in BoundaryCopy) and (not (x, y-1) in Polyomino) and (not (x, y-1) in Forbidden) and (not (x, y-1) in Forbid) and not ((y-1)<0 or ((y-1)<1 and x<0)):
                AddToBoundary.append((x, y-1))
            NewPolyominoes.append((Polyomino+[cell], BoundaryCopy+AddToBoundary, Forbidden+Forbid))
    return NewPolyominoes

def Redelmeier(N):
    polys = [([], [(0, 0)], [])]
    for i in range(N):
        polys = RedelmeiersGhost(polys)
    return [poly for (poly, bondary, forbidden) in polys]

def copyList(lst):
    copy = []
    for elmnts in lst:
        copy.append(elmnts)
    return copy

def isKissing(Polyomino):
    for (x, y) in Polyomino:
        if ((x+1, y+1) in Polyomino and not ((x+1, y) in Polyomino) and not ((x, y+1) in Polyomino)):
            return True
        if ((x-1, y+1) in Polyomino and not ((x-1, y) in Polyomino) and not ((x, y+1) in Polyomino)):
            return True
    return False

def CheckerBoardDifference(Polyomino):
    Black = 0
    White = 0
    for (x, y) in Polyomino:
        if (x+y)%2 == 0:
            White = White + 1
        else:
            Black = Black + 1
    return White - Black

print(Redelmeier(5))

