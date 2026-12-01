import pygame 


class Slider:

    def __init__(self,x,y,width,min_value,max_value,value,label):

        self.x = x
        self.y = y
        self.width = width

        self.min_value = min_value
        self.max_value = max_value
        self.value = value

        self.dragging = False 

        self.label = label 


    def draw(self,screen,font):

        pygame.draw.line(
            screen,
            (150,150,150),
            (self.x, self.y),
            (self.x + self.width, self.y),
            5
        )

        ratio = (self.value - self.min_value) / (self.max_value - self.min_value)

        handle_x = int(self.x + ratio*self.width)

        pygame.draw.circle(
            screen,
            (50,200,50),
            (handle_x, self.y),
            10
        )

        text = font.render(
            f"{self.label}: {self.value:.2f}", # .2f approximates a number with precission to 2 places after comma
            True,
            (255,255,255)
        )

        screen.blit(text, (self.x, self.y - 35))


    def update_value(self, mouse_x):

        ratio = (mouse_x - self.x) / self.width

        if ratio > 1:
            ratio = 1

        if ratio < 0:
            ratio = 0

        self.value = self.min_value + ratio*(self.max_value-self.min_value)
        

    def handle_event(self,event):

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:

                mouse_x,mouse_y = event.pos

                if (self.x <= mouse_x <= self.x + self.width
                        and abs(mouse_y - self.y) <= 10):

                    self.dragging = True
                    self.update_value(mouse_x)

        if event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:
                self.dragging = False 

        if event.type == pygame.MOUSEMOTION:
            if self.dragging:
                self.update_value(event.pos[0])

                    
