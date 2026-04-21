from pydantic_settings import BaseSettings, SettingsConfigDict
# Pydantic kütüphanesinden ayar okuma özelliklerini projeye dahil eder.
# BaseSettings, ortam değişkenlerini doğrudan Python sınıflarına çevirmemizi sağlayan araçtır.

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")  # ayarların .env dosyasından çekilmesi emrediliyor.
    
    DB_CONNECTION:str   #.env dosyasındaki DB_CONNECTION değişkenini okunacak ve formatı str
    SECRET_KEY:str
    ALGORITHM:str
    EXP_TIME:int

settings = Settings()

print(settings.DB_CONNECTION)



# settings.py .env'deki gizli ayarları okuyup kodun anlayacağı hale getirir

# pydantic-settings kütüphanesini kullanarak, yazdığınız .env dosyasındaki metin tabanlı değişkenleri alıp,
# uygulamanın kullanabileceği "tip güvenli (type-safe)" Python nesnelerine çevirir.
# Kısacası ortam değişkenlerini okuyup düzenleme işlemini yapar.