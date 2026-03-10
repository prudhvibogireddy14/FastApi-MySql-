# import modules
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from mysql.mysql import Base, engine, get_db
from mysql.model import User
from mysql.schema import InputValUser, OutputValUser

# create fastAPI instance
app = FastAPI()

# Create DB tables / model
Base.metadata.create_all(bind = engine)

# Define Endpoints for database session testing
# Define Endpoints
@app.get('/sql')
# Request Handeling
def sql_testing(db:Session = Depends(get_db)):
    return {
        'message':'DB table Created Successfully'
    }

# =============== insert =============== 
# Define Endpoints
@app.post('/sql/insert')
# Request Handeling
def insert(user:InputValUser,db:Session = Depends(get_db)):
    new_user = User(name = user.name)
    db.add(new_user)
    db.commit()
    return {
        'message':'User Added Successfully'
    }

# =============== retrieve all users =============== 
@app.get('/sql/users')
def get_all_users(db:Session = Depends(get_db)):
    users = db.query(User).all()
    return users

# =============== retrieve user by id =============== 
@app.get('/sql/users/{user_id}')
def get_user_by_id(user_id: int, db:Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return {'message': 'User not found'}
    return user

# =============== update user =============== 
@app.put('/sql/users/{user_id}')
def update_user(user_id: int, user: InputValUser, db:Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.id == user_id).first()
    if not existing_user:
        return {'message': 'User not found'}
    existing_user.name = user.name
    db.commit()
    return {'message': 'User Updated Successfully'}

# =============== delete user =============== 
@app.delete('/sql/users/{user_id}')
def delete_user(user_id: int, db:Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return {'message': 'User not found'}
    db.delete(user)
    db.commit()
    return {'message': 'User Deleted Successfully'}
