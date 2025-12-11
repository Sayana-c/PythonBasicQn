def move_rover(x,y,direction,commands):
    
    left_turn={
        'N':'W',
        'W':'S',
        'S':'E',
        'E':'N'
        }
    right_turn={
        'N':'E',
        'E':'S',
        'S':'W',
        'W':'N'
        }
    Movement={
        'N': (0,1),
        'S':(0,-1),
        'E':(1,0),
        'W':(-1,0)
        }
    
    for cmd in commands:
        if cmd=='L':
            direction= left_turn[direction]
        elif cmd=='R':
            direction= right_turn[direction]
        elif cmd=='M':
            dx,dy = Movement[direction]
            x= dx+x
            y= dy+y
    return x,y,direction
    
x=int(input("Enter x coordinate:"))
y=int(input("Enter y coordinate:"))
direction=input("Enter direction(N,S,W,E):")
commands= input("Enter commands(L,R,M):")
#move_rover(1, 2, 'N', 'LMLMLMLMM')
X1,Y1,d=move_rover(x, y, direction, commands)
print("Answer:",X1,Y1,d)