import cv2
from PIL import Image,ImageEnhance
from PIL import *
from rich.console import Console
from rich.text import Text

import math

import os

import sys

import traceback

def start():
    def draw(f_of_c=1):
        factor_of_contrast = f_of_c #(standart is 1.25)
        k_w = 1

        def get_average_color(img, x, y, w, h):
            rr=0
            rg=0
            rb=0

            for i in range(max(h,1)):
                for j in range(max(w,1)):
                    rr+=pix[x+j, y+i][0]
                    rg+=pix[x+j, y+i][1]
                    rb+=pix[x+j, y+i][2]

            return (int(min(255,rr//max(w*h,1)*k_w)), int(min(255,rg//max(w*h,1)*k_w)), int(min(255,rb//max(w*h,1)*k_w)))



        #is_rev = input("Position the console as you like and and press Enter. Reverse palette? (y/n): ")
        
        
        ret, frame = cap.read()

        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        image = Image.fromarray(rgb_frame).convert('RGB') 
        enhancer = ImageEnhance.Contrast(image)
        image = enhancer.enhance(factor_of_contrast) 
        pix = image.load()

        a = Text()

        n_y = 0

        for y in range(math.floor(console_image_height/2)):
            for x in range(console_image_width-1):
                rgb_color = get_average_color(image, math.floor(x*k), math.floor(y*k*2), math.floor(k), math.floor(k))
                
                ch = pol[int((rgb_color[0]+rgb_color[1]+rgb_color[2])/3 // (256 / len(pol)))]

                a.append(ch, style=f"rgb({rgb_color[0]},{rgb_color[1]},{rgb_color[2]})")

            a.append("\n")
            n_y = y
        for i in range(console_height-n_y):
            a.append("\n")
        console.print(a,end="")
    cap = cv2.VideoCapture(int(input("Camera number: ")))
    with open("pol.txt", "r", encoding="utf-8") as file:
        pol = file.readline().strip('\n')
    if pol == "":
        pol = ' .`^*-~+=:;>rilkdb#MW8&%$@'
    is_rev = input("Position the console as you like and and press Enter. Reverse palette? (y/n): ")
    if is_rev == "y":
        pol = pol[::-1]
    if sys.platform == "win32":
        os.system('') 
    console = Console(color_system="truecolor", force_terminal=True)

    cap.read()
    ret, frame = cap.read()
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    image = Image.fromarray(rgb_frame).convert('RGB') 
    console_width = os.get_terminal_size().columns
    console_height = os.get_terminal_size().lines - 1
    image_width = image.size[0] 
    image_height = image.size[1] 
    k = max([image_width/console_width, image_height/2/console_height])
    console_image_width = math.floor(image_width/k)
    console_image_height = math.floor(image_height/k)

    print("Cheeeeese!!!")

    while True:
        try:
            draw()
        except Exception:
            traceback.print_exc()
            input() 


if __name__ == '__main__':
    start()