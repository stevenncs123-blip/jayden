import turtle
screen=turtle.Screen()
screen.tracer(0)
t1_fw=[]
t1_mf=[]
t1_dm=[]
t2_fw=[]
t2_mf=[]
t2_dm=[]

t1_fwl=[(-50,0),(-100,100),(-100,-100)]
t1_mfl=[(-120,0),(-150,150),(-150,-150)]
t1_dml=[(-200,50),(-200,-50),(-200,200),(-200,-200)]
t2_fwl=[(50,0),(100,100),(100,-100)]
t2_mfl=[(120,0),(150,150),(150,-150)]
t2_dml=[(200,50),(200,-50),(200,200),(200,-200)]

gk1=turtle.Turtle()
gk1.penup()
gk1.goto(-250,0)
gk1.shape('triangle')
gk1.color('red')
gk1.shapesize(1)

gk2=turtle.Turtle()
gk2.penup()
gk2.goto(250,0)
gk2.shape('triangle')
gk2.color('blue')
gk2.shapesize(1)

net=turtle.Turtle()
net.penup()
net.goto(-300,0)
net.shape('square')
net.color('red')
net.shapesize(10,0.1)

net=turtle.Turtle()
net.penup()
net.goto(300,0)
net.shape('square')
net.color('blue')
net.shapesize(10,0.1)

ball=turtle.Turtle()
ball.goto(0,0)
ball.shape('circle')
ball.shapesize(1)

for x in range(0,len(t1_fwl),1):
    t=turtle.Turtle()
    t.penup()
    t.goto(t1_fwl[x])
    t.shape('triangle')
    t.color('red')
    t.shapesize(1)

for x in range(0,len(t2_fwl),1):
    t=turtle.Turtle()
    t.penup()
    t.goto(t2_fwl[x])
    t.shape('triangle')
    t.color('blue')
    t.shapesize(1)
    
for x in range(0,len(t1_mfl),1):
    t=turtle.Turtle()
    t.penup()
    t.goto(t1_mfl[x])
    t.shape('triangle')
    t.color('red')
    t.shapesize(1)

for x in range(0,len(t2_mfl),1):
    t=turtle.Turtle()
    t.penup()
    t.goto(t2_mfl[x])
    t.shape('triangle')
    t.color('blue')
    t.shapesize(1)
    
for x in range(0,len(t1_dml),1):
    t=turtle.Turtle()
    t.penup()
    t.goto(t1_dml[x])
    t.shape('triangle')
    t.color('red')
    t.shapesize(1)

for x in range(0,len(t2_dml),1):
    t=turtle.Turtle()
    t.penup()
    t.goto(t2_dml[x])
    t.shape('triangle')
    t.color('blue')
    t.shapesize(1)


while True:
    screen.update()