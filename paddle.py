import turtle
import random

import time

#screen
sc=turtle.Screen()
sc.setup(600,400)
sc.bgcolor('red')
sc.tracer(0)

#paddle
paddle=turtle.Turtle()
paddle.shape('square')
paddle.color('white')
paddle.speed(0)
paddle_width=130
paddle.penup()
paddle.goto(0,-180)

#ball
ball=turtle.Turtle()
ball.shape('circle')
ball.color('black')
ball.speed(0)
ball_width=130
ball.penup()
ball.goto(0,0)
ball.dx=2
ball.dy=-2

#bricks
bricks=[]

colors=['green','yellow','orange','blue','pink']
for row in range(5):
    for col in range(-250,300,80):
        brick=turtle.Turtle()
        brick.shape('square')
        brick.color(colors[row])
        brick.speed(0)
        brick.penup()
        brick.goto(col,150-(row*30))
        bricks.append(brick)

#score
lives=3
score=0
pen=turtle.Turtle()
pen.color('black')
pen.penup()
pen.goto(0,170)

pen.write(f'Score: {score}, Lives: {lives}',align='center',font=('Arial',16,'bold'))

pen.hideturtle()

#movement
def left():
    x=paddle.xcor()
    if x-paddle_width//2>-450:
        paddle.setx(x-50)
    
def right():
    x=paddle.xcor()
    if x+paddle_width//2<450:
        paddle.setx(x+50)

sc.listen()
sc.onkey(left,'Left')
sc.onkey(right,'Right')


start_game=False
def start(x,y):
    global start_game
    start_game=True

sc.onclick(start)

#game loop
while True:
    sc.update()
    time.sleep(0.01)
    if not start:
        continue
    
    #move the ball
    ball.setx(ball.xcor()+ball.dx)
    ball.sety(ball.ycor()+ball.dy)

    #ball collison with walls
    if ball.xcor() > 290 or ball.xcor() < -290:
        ball.dx *= -1
    if ball.ycor() > 190:
        ball.dy *= -1
    if ball.ycor() < -190:
        ball.dy *=-1
        ball.goto(0,0)
        start_game=False
        
        pen.clear()
        
        lives-=1
        pen.write(f'Lives: {lives}',align='center',font=('Arial',16,'bold'))
        if lives==0:
            pen.penup()
            pen.goto(0,0)
            
            pen.write('You Lose',align='center',font=('Arial',40,'bold'))
            ball.hideturtle()
            paddle.hideturtle()

            break
            
        
    #ball collison with paddle

    if (ball.ycor() > -180 and ball.ycor() < -170) and ((paddle.xcor()-paddle_width//2 < ball.xcor() < paddle.xcor()+paddle_width//2) ):
        ball.dy *= -1

    #ball collison with bricks

    for brick in bricks:
        if abs(ball.xcor()-brick.xcor())<40 and abs(ball.ycor()-brick.ycor())<50:
            ball.dy *= -1
            brick.hideturtle()
            bricks.remove(brick)
            score+=10
            pen.clear()
            pen.write(f'Score: {score}',align='center', font=('Arial',16,'bold'))
            sc.update()
    
    #check for winning
    if not bricks:
        pen.penup()
        pen.goto(0,0)
        pen.pendown()
        pen.write('You Win',align='center',font=('Arial',40,'bold'))
        ball.hideturtle()
        paddle.hideturtle()
        break

sc.mainloop()
