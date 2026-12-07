from fastapi import FastAPI
from fastapi.params import Body

app = FastAPI()


@app.get('/')
async def root():
    return {"message":"Welcome to my api!"}

@app.get('/posts')
def get_posts():
    return {'data':'This is your post'}


@app.post('/createposts')
def create_post(payload: dict = Body(...)):
    print(payload)
    return {'message':'Successfully created post'}

