from src.tasks.dtos import TaskSchema
from sqlalchemy.orm import Session # veritabanı olayları için işlem havuzu(Session) başlatır,
from src.tasks.models import TaskModel
from fastapi import HTTPException  #http errorları döndürür
from src.user.models import UserModel

def create_task(body:TaskSchema, db:Session, user:UserModel):
    data = body.model_dump()
    new_task = TaskModel(title = data["title"],
                         description = data["description"],
                         is_completed = data["is_completed"],
                         user_id = user.id)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task

def get_tasks(db:Session, user:UserModel):
    tasks = db.query(TaskModel).filter(TaskModel.user_id == user.id).all() # Kullanıcı sadece kendi görevlerini görebilir.
    return tasks

def get_one_task(task_id:int, db:Session):
    one_task = db.query(TaskModel).get(task_id)
    if not one_task:
        raise HTTPException(404, detail="Task Id is Incorrect") #bulunamadı (not found) hatası
    
    return one_task

def update_task(body:TaskSchema, task_id:int, db:Session, user:UserModel):
    one_task:TaskModel =  db.query(TaskModel).get(task_id)
    if not one_task:
        raise HTTPException(404, detail="Task Id is Incorrect")
    
    if one_task.user_id != user.id:
        raise HTTPException(401, detail="You are not allowed to update this task")

    body = body.model_dump() #yeni verileri alıp python dict yaptık
    for field, value in body.items(): #key'ler field, değerleri value oluyo
        setattr(one_task, field, value) #setattr: gömülü sistem fonksiyonudur. update işlemini yapar

    db.add(one_task)
    db.commit()
    db.refresh(one_task)
    return one_task

def delete_task(task_id:int, db:Session, user:UserModel):
    one_task =  db.query(TaskModel).get(task_id)
    if not one_task:
        raise HTTPException(404, detail="Task Id is Incorrect")
    
    if one_task.user_id != user.id:
        raise HTTPException(401, detail="You are not allowed to delete this task")

    db.delete(one_task)
    db.commit()
    return None


# Uygulamanın İş Mantığı (Business Logic) Katmanıdır.
# Asıl operasyonların, yani veritabanına ekleme (Create), okuma (Read),
# güncelleme (Update) ve silme (Delete) - kısaca CRUD işlemlerinin - gerçekleştirildiği yerdir