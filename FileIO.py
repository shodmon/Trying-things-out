import os

folder = os.path.dirname(__file__)  
file_path = os.path.join(folder, "myfile.txt")

with open(file_path, "a") as file:
    file.write("Hello\n")
