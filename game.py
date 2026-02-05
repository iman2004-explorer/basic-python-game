import tkinter as tk
import random
from copy import deepcopy

class GameSuite:
    def __init__(self):
        self.root=tk.Tk()
        self.root.title("Game Suite")
        self.user=""
        self.score={"Snake":0,"TicTacToe":0,"Chess":0}
        self.main_menu()
        self.root.mainloop()

    def main_menu(self):
        for w in self.root.winfo_children(): w.destroy()
        tk.Label(self.root,text="Enter Name:").pack(pady=6)
        e=tk.Entry(self.root)
        e.pack()
        def save():
            name=e.get().strip()
            self.user=name if name else "Player"
            self.menu()
        tk.Button(self.root,text="OK",command=save).pack(pady=6)

    def menu(self):
        for w in self.root.winfo_children(): w.destroy()
        tk.Label(self.root,text=f"Welcome {self.user}",font=("Arial",18)).pack(pady=8)
        tk.Button(self.root,text="Play Snake",width=20,command=self.snake).pack(pady=6)
        tk.Button(self.root,text="Play Tic Tac Toe (vs Computer)",width=30,command=self.tictactoe).pack(pady=6)
        tk.Button(self.root,text="Play Chess (vs Computer)",width=30,command=self.chess).pack(pady=6)
        tk.Label(self.root,text=f"Session Scores",font=("Arial",14)).pack(pady=8)
        tk.Label(self.root,text=f"Snake: {self.score['Snake']}   TicTacToe: {self.score['TicTacToe']}   Chess: {self.score['Chess']}").pack()

    def snake(self):
        for w in self.root.winfo_children(): w.destroy()
        c=tk.Canvas(self.root,width=400,height=400,bg="black"); c.pack()
        snake=[(200,200),(210,200),(220,200)]
        food=(random.randrange(0,400,10),random.randrange(0,400,10))
        direction="Left"
        running=True

        def draw():
            c.delete("all")
            for x,y in snake: c.create_rectangle(x,y,x+10,y+10,fill="green")
            c.create_oval(food[0],food[1],food[0]+10,food[1]+10,fill="red")
            c.create_text(200,10,text=f"Score: {self.score['Snake']}",fill="white",font=("Arial",12))

        def move():
            nonlocal food,direction,running
            if not running: return
            x,y=snake[0]
            if direction=="Left": x-=10
            if direction=="Right": x+=10
            if direction=="Up": y-=10
            if direction=="Down": y+=10
            new=(x,y)
            if x<0 or x>390 or y<0 or y>390 or new in snake:
                running=False
                self.menu()
                return
            snake.insert(0,new)
            if new==food:
                self.score['Snake']+=10
                food=(random.randrange(0,400,10),random.randrange(0,400,10))
            else:
                snake.pop()
            draw()
            self.root.after(100,move)

        def key(e):
            nonlocal direction
            if e.keysym in ["Left","Right","Up","Down"]:
                direction=e.keysym

        self.root.bind("<Key>",key)
        draw()
        move()

    def tictactoe(self):
        for w in self.root.winfo_children(): w.destroy()
        f=tk.Frame(self.root); f.pack(pady=8)
        board=["" for _ in range(9)]
        turn="X"
        buttons=[]

        def check(bd):
            wins=[(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
            for a,b,c in wins:
                if bd[a]==bd[b]==bd[c]!="" :
                    return bd[a]
            if all(cell!="" for cell in bd): return "Tie"
            return None

        def ai_move():
            for i in range(9):
                if board[i]=="":
                    board[i]="O"
                    if check(board)=="O":
                        buttons[i].config(text="O")
                        return
                    board[i]=""
            for i in range(9):
                if board[i]=="":
                    board[i]="X"
                    if check(board)=="X":
                        board[i]="O"
                        buttons[i].config(text="O")
                        return
                    board[i]=""
            empties=[i for i in range(9) if board[i]==""]
            if empties:
                pick=random.choice(empties)
                board[pick]="O"
                buttons[pick].config(text="O")

        def press(i):
            nonlocal turn
            if board[i]=="":
                board[i]=turn
                buttons[i].config(text=turn)
                r=check(board)
                if r:
                    if r=="X":
                        self.score['TicTacToe']+=5
                    elif r=="Tie":
                        self.score['TicTacToe']+=1
                    self.menu()
                    return
                ai_move()
                r=check(board)
                if r:
                    if r=="O":
                        pass
                    elif r=="Tie":
                        self.score['TicTacToe']+=1
                    self.menu()
                    return

        for i in range(9):
            b=tk.Button(f,text="",width=6,height=3,font=("Arial",20),command=lambda i=i: press(i))
            b.grid(row=i//3,column=i%3,padx=2,pady=2)
            buttons.append(b)
        tk.Button(self.root,text="Back to Menu",command=self.menu).pack(pady=6)

    def chess(self):
        for w in self.root.winfo_children(): w.destroy()
        c=tk.Canvas(self.root,width=480,height=520); c.pack()
        size=60
        origin=(10,10)
        board=[
            list("rnbqkbnr"),
            list("pppppppp"),
            list("........"),
            list("........"),
            list("........"),
            list("........"),
            list("PPPPPPPP"),
            list("RNBQKBNR"),
        ]
        selected=None
        valid_moves=[]
        turn_white=True
        running=True

        def in_bounds(r,c):
            return 0<=r<8 and 0<=c<8

        def color_of(piece):
            if piece=='.': return None
            return 'white' if piece.isupper() else 'black'

        def moves_for_piece(r,c):
            piece=board[r][c]
            if piece=='.': return []
            color='white' if piece.isupper() else 'black'
            p=piece.upper()
            moves=[]
            if p=='P':
                dir = -1 if color=='white' else 1
                start_row = 6 if color=='white' else 1
                if in_bounds(r+dir,c) and board[r+dir][c]=='.':
                    moves.append((r+dir,c))
                    if r==start_row and board[r+2*dir][c]=='.':
                        moves.append((r+2*dir,c))
                for dc in (-1,1):
                    nr, nc = r+dir, c+dc
                    if in_bounds(nr,nc) and board[nr][nc] != '.' and color_of(board[nr][nc])!=color:
                        moves.append((nr,nc))
            elif p=='N':
                for dr,dc in [(2,1),(2,-1),(-2,1),(-2,-1),(1,2),(1,-2),(-1,2),(-1,-2)]:
                    nr, nc = r+dr, c+dc
                    if in_bounds(nr,nc):
                        if board[nr][nc]=='.' or color_of(board[nr][nc])!=color:
                            moves.append((nr,nc))
            elif p in ('B','R','Q'):
                dirs=[]
                if p in ('B','Q'):
                    dirs += [(-1,-1),(-1,1),(1,-1),(1,1)]
                if p in ('R','Q'):
                    dirs += [(-1,0),(1,0),(0,-1),(0,1)]
                for dr,dc in dirs:
                    nr, nc = r+dr, c+dc
                    while in_bounds(nr,nc):
                        if board[nr][nc]=='.':
                            moves.append((nr,nc))
                        else:
                            if color_of(board[nr][nc])!=color:
                                moves.append((nr,nc))
                            break
                        nr += dr; nc += dc
            elif p=='K':
                for dr in (-1,0,1):
                    for dc in (-1,0,1):
                        if dr==0 and dc==0: continue
                        nr, nc = r+dr, c+dc
                        if in_bounds(nr,nc):
                            if board[nr][nc]=='.' or color_of(board[nr][nc])!=color:
                                moves.append((nr,nc))
            return moves

        def move_piece(r1,c1,r2,c2):
            nonlocal running
            piece=board[r1][c1]
            target=board[r2][c2]
            board[r2][c2]=piece
            board[r1][c1]='.'
            if piece.upper()=='P':
                if (piece.isupper() and r2==0) or (piece.islower() and r2==7):
                    board[r2][c2]='Q' if piece.isupper() else 'q'
            if target.upper()=='K':
                running=False

        def draw():
            c.delete("all")
            ox,oy=origin
            for r in range(8):
                for col in range(8):
                    x=ox+col*size; y=oy+r*size
                    color="#EEEED2" if (r+col)%2==0 else "#769656"
                    c.create_rectangle(x,y,x+size,y+size,fill=color,outline="")
            for r in range(8):
                for col in range(8):
                    piece=board[r][col]
                    if piece!='.':
                        x=ox+col*size+size//2; y=oy+r*size+size//2
                        c.create_text(x,y,text=piece,font=("Arial",20,"bold"))
            status_text=f"{'White' if turn_white else 'Black'} to move"
            c.create_text(240,500,text=status_text,font=("Arial",12))

        def ai_move():
            all_moves=[]
            for r in range(8):
                for c0 in range(8):
                    piece=board[r][c0]
                    if piece!='.' and color_of(piece)=='black':
                        mv=moves_for_piece(r,c0)
                        for (nr,nc) in mv:
                            all_moves.append((r,c0,nr,nc))
            if all_moves:
                r1,c1,r2,c2=random.choice(all_moves)
                move_piece(r1,c1,r2,c2)

        def click(event):
            nonlocal selected,valid_moves,turn_white,running
            if not running: return
            ox,oy=origin
            mx,my=event.x,event.y
            if not (ox<=mx<=ox+8*size and oy<=my<=oy+8*size): return
            col=(mx-ox)//size; row=(my-oy)//size
            if selected is None:
                if board[row][col]!='.' and color_of(board[row][col])=='white' and turn_white:
                    selected=(row,col)
                    valid_moves=moves_for_piece(row,col)
            else:
                if (row,col) in valid_moves and turn_white:
                    r1,c1=selected
                    move_piece(r1,c1,row,col)
                    turn_white=False
                    draw()
                    self.root.update()
                    if not running:
                        if board[row][col].isupper():
                            self.score['Chess']+=15
                        self.menu()
                        return
                    ai_move()
                    if not running:
                        self.score['Chess']+=15
                        self.menu()
                        return
                    turn_white=True
                selected=None
                valid_moves=[]

        draw()
        c.bind("<Button-1>",click)
        tk.Button(self.root,text="Back to Menu",command=self.menu).pack(pady=6)

GameSuite()
