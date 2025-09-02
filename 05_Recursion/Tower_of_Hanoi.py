def tower_of_Hanoi(levels):
    move_Tower(levels, "A", "C", "B")   #"B" is auxalry


def move_Tower(l, fr, to, ax):
    if l == 1:                         #Base Case
        print_Move(l, fr, to)
        return
    
    move_Tower(l-1, fr, ax, to)        #Induction Case: calling function 2 time or 2 loops
    print_Move(l, fr, to)
    move_Tower(l-1, ax, to, fr)
    

def print_Move(l, fr, to):
    print(f"Move {l} : from {fr} to {to}" )

tower_of_Hanoi(3)