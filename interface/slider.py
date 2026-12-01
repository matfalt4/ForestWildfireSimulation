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
