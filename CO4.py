# COnnect4
import ti_plotlib as plt
from time import sleep
b=[[[],[]],[[],[]],[[],[]]]
def draw(t):
  plt.cls()
  plt.axes("on")
  for i in range(3):
    if i==0:
      plt.color(0,0,255)
    elif i==1:
      plt.color(255,0,0)
    else:
      plt.color(0,255,0)
    plt.scatter(b[i][0],b[i][1],"o")
  plt.show_plot(t)
def pt(t,c,x,y):
  if c==0:
    plt.color(0,0,255)
  elif c==1:
    plt.color(255,0,0)
  else:
    plt.color(0,255,0)
  plt.scatter([x],[y],"o")
  plt.show_plot(t)
def at(x,y):
  for i in range(3):
    if cat(b[i],x,y):
      return True
  return False
def cat(a,x,y):
  for p in range(len(a[0])):
    if a[0][p]==x and a[1][p]==y:
      return True
  return False
def win(a,x,y):
  for i in range(4):
    l=1
    for d in range(-1,1,2):
      u=x
      v=y
      while True:
        if i==3:
          u-=d
        elif i!=1:
          u+=d
        if i!=0:
          v+=d
        if cat(a,u,v) or cat(b[2],u,v):
          l+=1
        else:
          break
    if l>=4:
      return True
  return False
def put(c):
  x=0
  while x<=0 or x>6:
    try:
      x=int(input())
    except KeyboardInterrupt:
      raise
    except:
      x=0
  y=5
  if at(x,y):
    put(c)
    return
  p=len(b[c][0])
  b[c][0].append(x)
  b[c][1].append(y)
  pt(0.25,c,x,y) 
  while not at(x,y-1) and y>1:
    y-=1
    b[c][1][p]=y
    pt(0.25,c,x,y) 
  draw(0.25)
  if c==2:
    return win(b[0],x,y) or win(b[1],x,y)
  else:
    return win(b[c],x,y)
  
plt.auto_window([-15,15],[-8,10])
draw(1)
t=1
m=0
print("Welcome to Co4")
sleep(1)
print("Red")
while True:
  m+=1
  if put(t):
    break
  else:
    # 15 Moves
    if m==15:
      t=2
      print("Green")
    elif t==1:
      t=0
      print("Blue")
    else:
      t=1
      print("Red")
print("Win!")
sleep(3)