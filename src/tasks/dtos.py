from pydantic import BaseModel  # FastAPI'n veri doğrulamada arka planda kullandığı kütüphanedir

class TaskSchema(BaseModel): #dışardan gönderilen verinin yapısıdır.
    title: str
    description: str
    is_completed: bool = False

class TaskResponseSchema(BaseModel):  #içerden dışarı giden verinin yapısıdır
    id: int
    title: str
    description: str
    is_completed: bool
    user_id: int | None = 0


# Uygulamanın Veri Doğrulama Katmanıdır. 
# Kullanıcı istek attığında gelen verileri veya kullanıcıya yanıtlarken dönecek verilerin şemalarını belirler
# ve doğru veri türünde (string, bool vb) olduğunu teyit eder.