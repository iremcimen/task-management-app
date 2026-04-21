from fastapi import APIRouter, Depends, status #apirouter:URL gruplarını ayırmak içindir., depends: Güvenli bir şekilde geçici oturum başlatmak için (Dependencies) yapısıdır.
from src.tasks import controller
from src.tasks.dtos import TaskSchema,TaskResponseSchema
from src.utils.db import get_db
from typing import List
from sqlalchemy.orm import Session
from src.utils.helpers import is_authenticated
from src.user.models import UserModel


task_routes = APIRouter(prefix="/tasks") 

# http://127.0.0.1:8000/tasks/create
@task_routes.post("/create", response_model=TaskResponseSchema, status_code=status.HTTP_201_CREATED)
def create_task(body: TaskSchema, db:Session = Depends(get_db), user:UserModel = Depends(is_authenticated)):
    return controller.create_task(body, db, user)


# get endpointi kullanarak tüm dataları fetch etme
# http://127.0.0.1:8000/tasks/all_tasks
@task_routes.get("/all_tasks", response_model=List[TaskResponseSchema], status_code=status.HTTP_200_OK)
def get_all_tasks(db:Session = Depends(get_db), user:UserModel = Depends(is_authenticated)):
    return controller.get_tasks(db, user)


# get endpointi kullanarak id'ye göre seçtiğimiz datayı fetch etme
# http://127.0.0.1:8000/tasks/one_tasks/1
# path_parameter
@task_routes.get("/one_task/{task_id}", response_model=TaskResponseSchema, status_code=status.HTTP_200_OK)
def get_one_task(task_id: int, db:Session = Depends(get_db), user:UserModel = Depends(is_authenticated)):
    return controller.get_one_task(task_id, db)


# put endpointi kullanarak id'ye göre seçtiğimiz datayı güncelliyoruz
# http://127.0.0.1:8000/tasks/update_task/1
@task_routes.put("/update_task/{task_id}", response_model=TaskResponseSchema, status_code=status.HTTP_201_CREATED)
def update_task(body:TaskSchema, task_id:int, db:Session = Depends(get_db), user:UserModel = Depends(is_authenticated)):
    return controller.update_task(body, task_id, db, user)


# delete endpointi kullanarak id'ye göre seçtiğimiz datayı siliyoruz
# http://127.0.0.1:8000/tasks/delete_task/1
@task_routes.delete("/delete_task/{task_id}", response_model=None, status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id:int, db:Session = Depends(get_db), user:UserModel = Depends(is_authenticated)):
    return controller.delete_task(task_id, db, user)


# Uygulamanın Yönlendirme Katmanıdır.
# Uygulamaya dışarıdan gelinebilecek URL (API endpoint / uç noktası) kapılarını tanımlar.
# Gelen istekleri karşılar ve asıl işlemi yapması için controller.py içindeki ilgili fonksiyona yönlendirir.




# user: UserModel = Depends(is_authenticated) kodunu router'daki fonksiyona parametre olarak verdiğinizde,
# FastAPI isteği create_task veya delete_task fonksiyonuna sokmadan önce durdurur ve is_authenticated fonksiyonunu çalıştırır.
# Eğer kişi token göndermemişse veya sahte bir token göndermişse,
# is_authenticated hata fırlatır (401 Unauthorized) ve işlem daha tasks/controller.py dosyasına hiç ulaşmadan girişte engellenir.

