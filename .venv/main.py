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
    db.refresh(new_user)
    return {
        'message':'Insertion Successfully'
    }


# =============== retrieve ================
# Define Endpoints
@app.get('/sql/retrival',response_model = list[OutputValUser])
# Request Handeling
def retrieve(db:Session = Depends(get_db)):
    return db.query(User).all()

# ================ update ================
# Define Endpoints
@app.put('/sql/update')
# Request Handeling
def update(id:int, user : InputValUser ,db:Session = Depends(get_db)):
    existing_user = db.query(User).filter(id==User.id).first()
    
    existing_user.name=user.name
    existing_user.is_deleted=True
    
    db.commit()
    db.refresh(existing_user)

    return {
        'message':'Updated Successfully'
    }


# ================ delete ================ 
# Define Endpoints
@app.delete('/sql/delete')
# Request Handeling
def delete(id:int, db:Session = Depends(get_db)):
    existing_user = db.query(User).filter(id==User.id).first()
    
    db.delete(existing_user)
    db.commit()
    
    return {
        'message':'Delete Successfully'
    }