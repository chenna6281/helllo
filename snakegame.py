import turtle,time,random
delay=0.1

wn=turtle.Screen()
wn.title("Snake Game")
wn.bgcolor('green')

wn.setup(width=600,height=600)
wn.tracer(0)
#Window  setup done here

#Create Snake head here
head=turtle.Turtle()
head.speed(0)
head.shape('circle')
head.color('red')
head.goto(0,0)
head.penup()
head.direction='stop'
#set up the food
food=turtle.Turtle()
food.speed(0)
food.shape('triangle')
food.color('white')
food.penup()
food.goto(random.randint(-290,290),random.randint(-290,290))

#Score
score=0
pen=turtle.Turtle()
pen.speed(0)
pen.color('Black')
pen.penup()
pen.goto(160,250)
pen.shape('square')
pen.write(f'SCORE:{score}',align='center',font=("courier",24,"bold"))



def up():
    if head.direction!='down':
       head.direction='up'
def down():
    if head.direction!='up':
        head.direction='down'
def right():
    if head.direction!='left':
        head.direction='right'
def left():
    if head.direction!='right':
       head.direction='left'

wn.listen()
wn.onkeypress(up,'Up')
wn.onkeypress(down,'Down')
wn.onkeypress(right,'Right')
wn.onkeypress(left,'Left')
body=[]


def move():
    if head.direction == 'up':
        y=head.ycor()
        head.sety(y+20)

    if head.direction=='down':
        y=head.ycor()
        head.sety(y-20)
        
    if head.direction=='right':
        x=head.xcor()
        head.setx(x+20)
        
    if head.direction=='left':
        x=head.xcor()
        head.setx(x-20)
        
while True:
    wn.update()
    pen.hideturtle()
    if head.xcor()>290 or  head.ycor()>290 or head.xcor()<-290 or head.ycor()< -290 :

        time.sleep(2)
        head.directions='stop'
        head.goto(0,0)
        
        for  i in body:
            i.goto(1000,1000)
        body.clear()
        score=0
        pen.clear()
        pen.write(f'SCORE:{score}',align='center',font=("courier",24,"bold"))
    if head.distance(food) <20:
        food.goto(random.randint(-290,290),random.randint(-290,290))
        new_body=turtle.Turtle()
        new_body.shape('square')
        new_body.color('black')
        new_body.penup()
        body.append(new_body)
        score+=10
        pen.clear()
        pen.write(f'SCORE:{score}',align='center',font=("courier",24,"bold"))
    for i in range(len(body)-1,0,-1):
        x=body[i-1].xcor()
        y=body[i-1].ycor()
        body[i].goto(x,y)
    if len(body)>0:
        x=head.xcor()
        y=head.ycor()
        body[0].goto(x,y)
    move()
    for  i in body:
        if i.distance(head)<20:
            time.sleep(2)
            head.direction='step'
            for i in body:
                i.goto(1000,1000)
            body.clear()
            score=0
            pen.clear()
            pen.write(f'SCORE:{score}',align='center',font=("courier",24,"bold"))
    time.sleep(delay)






wn.mainloop()
