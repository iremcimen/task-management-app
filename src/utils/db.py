from sqlalchemy import create_engine  #motor kurulumu
from sqlalchemy.orm import sessionmaker, declarative_base  #oturum oluşturucu - tablo modelleri için temel sınıf
from src.utils.settings import settings

Base = declarative_base()

engine = create_engine(url=settings.DB_CONNECTION)

LocalSession = sessionmaker(bind=engine)

def get_db():   #arka arkaya yapılan veritabanı isteklerini düzenli şekilde kapatıp açmak için tasarlanmış bir Generator (Üreteç) fonksiyonudur.
    session = LocalSession()  #Yeni bir veritabanı işlemi başlatır.
    try:
        yield session   #Sisteme "Al bu seansı, işlenmesi gereken işlemleri hallet" diyerek geçici olarak oturumu teslim eder.
    finally:
        session.close()  #İşlem bittikten sonra veya sistem hata verse bile hep çalışarak, veritabanı bağlantı seanslarının açık kalıp sistemi şişirmesini önlemek için o bağlantıyı güvenli şekilde kapatır.



# db.py ise bu gizli ayarları kullanarak gerçek veritabanı bağlantı motorunu kurar.

# SQLAlchemy kütüphanesini kullanarak, uygulamayla veritabanı arasındaki canlı köprüyü oluşturur.
# Python nesnelerinizin veritabanı tablolarına dönüştürülmesi (ORM - Object Relational Mapping)
# Veritabanı ile sorgu iletişimini başlatmak (oturum/session kurmak) bu dosyanın sorumluluğundadır.


# SQLAlchemy'nin veritabanı iletişim araçları : create_engine, sessionmaker, declarative_base

##1. Base = Uygulamanızda oluşturacağınız tüm veritabanı tabloları (Örneğin: Kullanıcı, Görev sınıfları vb.)
# bu Base sınıfından miras alarak tanımlanacaktır (SQLAlchemy ORM mimarisinin temel mantığıdır).

##2. engine = settings.py'dan gelen veritabanı URL'sini çalıştırarak asıl veritabanı bağlantı "Motor"unu (Engine) başlatır.
# Bütün SQL sorguları en nihayetinde bu motor üzerinden veritabanına iletilir.

##3. LocalSession = Bu motoru (bind=engine) kullanarak veritabanı ile "Oturum (Session)" açmak için
# bir fabrika fonksiyonu (Sessionmaker) tasarlar. Program, veritabanına veri kaydedeceği veya sorgu çekeceği
# her seferde bu LocalSession'ı kullanarak geçici bir seans başlatacaktır.
