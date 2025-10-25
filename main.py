from fastapi import FastAPI

file_path = 'data/main.txt'

def reading_file():
    with open(file_path, "r") as f:
        return f.read()
    
def writing_a_file(number):
    with open(file_path, "w") as f:
        f.write(str(number))

app = FastAPI()

@app.get('/number')
def accesssing_number():
    num = int(reading_file())
    if num == 3:
        writing_a_file(1)
    else:
        writing_a_file(num + 1)
    return {'number' : num}