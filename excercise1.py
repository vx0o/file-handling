from graphix import Window, Point, Text
import os

def read_file_in_shell(): #shell
    with open("poem.txt", "r") as f:
        for line in f:
            print(line.strip())
            
            
def read_file_on_click(): #graphix
    with open("poem.txt", "r") as f:
        lines = f.readlines()
    
    win = Window("File reader", 400, 300)
    
    y = 50
    for line in lines:
        win.get_mouse()
        text = Text(Point(200, y), line.strip())
        text.draw(win)
        y += 20
        
    win.get_mouse()
    win.close()
    
def count_lines():
    with open("poem.txt", "r") as f:
        lines = len(f.readlines())
        
        print(f"The file has {lines} lines")
        
def copy_files():
    with open("poem.txt", "r") as f1:
        lines = f1.readlines()
        
    with open("poem_copy.txt", "w+") as f2:
        f2.writelines(lines)
        f2.seek(0)
        print(f2.read())
    print("File coppied succesfully.")


def append_user_input():
    new_line = input("Enter a new line: ")
    with open("poem.txt","a") as f:
        f.write(new_line + "\n")
    with open("poem.txt", "r") as f:
        print(f.read())
    
        
def upper_file():
    with open ("poem.txt", "r") as f:
        text = f.read()
    print(text.upper())
    
def word_counter():
    total_words = 0
    with open("poem.txt","r") as f:
        for line in f:
            words = line.split(" ")
            total_words += len(words)
        
    print(total_words)
    
