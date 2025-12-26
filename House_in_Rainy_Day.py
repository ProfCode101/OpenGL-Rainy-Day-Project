from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random
import time



window_width = 2000
window_height = 1000
n_drops = 1000
rain_drop_speed = 10
rain_drop_length = 20
slant = 0
max_slant = 13
coord_rain = []
light_transition = 0.5

              

def color_mix(n, d, t):
    return n + (d - n) * t

def gradient_color(n, d, t):
    return (
        color_mix(n[0], d[0], t),
        color_mix(n[1], d[1], t),
        color_mix(n[2], d[2], t),
    )

def animate():
    update_rain()
    time.sleep(0.01)


def create_rain():
    global coord_rain
    coord_rain = []
    for i in range(n_drops):
        x = random.uniform(0, window_width)
        y = random.uniform(0, window_height)
        coord_rain.append([x, y])


def update_rain():
    global coord_rain
    
    for i in coord_rain:
        i[1] -= rain_drop_speed
        i[0] += slant
        if i[1] < -rain_drop_length:
            i[0] = random.uniform(0, window_width)
            i[1] = window_height + random.uniform(0, window_height * 0.25)
        if i[0] < -25 :
            i[0] = window_width + 25
        if i[0] > window_width + 25 :
            i[0] = -25

    glutPostRedisplay()
    glutIdleFunc(animate)

def draw_rain():
    glLineWidth(1.8)
    glBegin(GL_LINES)

    night_rain_color = (0.6, 0.8, 1)
    day_rain_color = (0.2 , 0.5, 0.8)

    rain_color = gradient_color(night_rain_color, day_rain_color, light_transition)

    glColor3f(rain_color[0], rain_color[1], rain_color[2])
    for x,y in coord_rain:
        glVertex2f(x, y)
        glVertex2f(x + slant * 2.0, y - rain_drop_length)

    glEnd()

def special_keys(key,x,y):

    global slant, light_transition
    if key == GLUT_KEY_LEFT:
        slant = max(slant - 0.5, -max_slant)
    elif key == GLUT_KEY_RIGHT:
        slant = min(slant + 0.5, max_slant)
    elif key == GLUT_KEY_UP:
        light_transition = min(light_transition + 0.05, 1.0)
    elif key == GLUT_KEY_DOWN:
        light_transition = max(light_transition - 0.05, 0.0)
    glutPostRedisplay()


def draw_trees():
    glBegin(GL_TRIANGLES)
    x1 , y1 = 0,400
    x2 , y2 = 100,400
    x3 , y3 = 50,500

    for i in range(20):
        glColor3f(0.4, 0.7, 0.1) 
        glVertex2f(x1,y1)
        glColor3f(0.4, 0.7, 0.1)
        glVertex2f(x2,y2)
        glColor3f(0.0, 0.35, 0.0)
        glVertex2f(x3,y3)
        x1 += 100
        x2 += 100
        x3 += 100
    glEnd()

def draw_house():

    glBegin(GL_TRIANGLES)
    #roof
    glColor3f(0.5,0.35,0.05)
    glVertex2f(450,500)
    glVertex2f(1550,500)
    glVertex2f(1000,800)

    #body
    glColor3f(0.36, 0.25, 0.20) #Trainge 1
    glVertex2f(500,500)
    glVertex2f(1000,200)
    glVertex2f(1500,500)

    glVertex2f(500,500) #Trainge 2
    glVertex2f(500,200)
    glVertex2f(1000,200)

    glVertex2f(1000,200) #Trainge 3
    glVertex2f(1500,200)
    glVertex2f(1500,500)

    glColor3f(1.0,1.0,1.0) #Window 1
    glVertex2f(700,300)
    glVertex2f(800,300)
    glVertex2f(800,400)
    glVertex2f(700,300)
    glVertex2f(800,400)
    glVertex2f(700,400)

    glVertex2f(1200,300) #Window 2
    glVertex2f(1300,300)
    glVertex2f(1300,400)
    glVertex2f(1200,300)
    glVertex2f(1300,400)
    glVertex2f(1200,400)


    glVertex2f(950,200) #Door
    glVertex2f(1050,200)
    glVertex2f(1050,400)
    glVertex2f(950,200)
    glVertex2f(1050,400)
    glVertex2f(950,400)

    glColor3f(0.0,0.0,0.0) #Knob
    glVertex2f(1040,300) 
    glVertex2f(1045,300)
    glVertex2f(1045,305)
    glVertex2f(1040,300) 
    glVertex2f(1045,305)
    glVertex2f(1040,305)
    glEnd()



    glLineWidth(3) #WINDOW DETAILS
    glBegin(GL_LINES)
    glColor3f(0.0,0.0,0.0)
    glVertex2f(750,300) #window 1
    glVertex2f(750,400) 
    glVertex2f(700,350)
    glVertex2f(800,350)

    glVertex2f(1250,300) #window 2
    glVertex2f(1250,400)
    glVertex2f(1200,350)
    glVertex2f(1300,350)
    glEnd()


def draw_sky():

    night_sky_color = (0.01, 0.05, 0.2)
    day_sky_color = (0.4, 0.7, 1.0)
    sky_color = gradient_color(night_sky_color, day_sky_color, light_transition)
    glBegin(GL_TRIANGLES)
    glColor3f(sky_color[0], sky_color[1], sky_color[2])
    glVertex2f(0,600)
    glVertex2f(2000,600)
    glVertex2f(2000,1000)

    glVertex2f(0,600)
    glVertex2f(2000,1000)
    glVertex2f(0,1000)
    
    glEnd()





def setup_projection():
    glViewport(0,0,2000,1000) #wet mud
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0,2000,0,1000,0,1)
    glMatrixMode(GL_MODELVIEW)


def display():
    glClearColor(0.4, 0.3, 0.2, 1)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT) 
    glLoadIdentity() 
    setup_projection()
    draw_trees()
    draw_sky()
    draw_house()
    draw_rain()
    
    glutSwapBuffers()   


def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGBA)
    glutInitWindowSize(2000,1000)
    glutInitWindowPosition(0,0)
    glutCreateWindow(b'House in Rainy Day')
    glutDisplayFunc(display)
    glutSpecialFunc(special_keys)
    create_rain()
    glutIdleFunc(animate)
    glutMainLoop()

    


if __name__ == "__main__":
    main()
