# Task Management Application

FastAPI kullanılarak geliştirilmiş, görev ve kullanıcı yönetimini sağlayan modern ve hızlı bir RESTful API uygulamasıdır. Kullanıcıların kayıt olmasını, giriş yapmasını (JWT tabanlı kimlik doğrulama) ve kendi görevlerini yönetmesini sağlar.

## Özellikler

* **Kullanıcı Yönetimi**: Kullanıcı kaydı ve JWT ile güvenli giriş işlemleri, şifre hashleme (pwdlib).
* **Görev Yönetimi**: Görev oluşturma, listeleme, güncelleme ve silme (CRUD) operasyonları.
* **Veritabanı**: PostgreSQL veritabanı kullanımı ve SQLAlchemy ile ORM entegrasyonu.
* **Veritabanı Migrasyonları**: Alembic ile versiyon kontrollü veritabanı mimarisi.
* **Otomatik Dokümantasyon**: Swagger UI ve ReDoc ile otomatik oluşturulan API dokümantasyonu.

## Kullanılan Teknolojiler

* **Python 3.10+**
* **FastAPI**: Yüksek performanslı web framework'ü.
* **SQLAlchemy & psycopg**: PostgreSQL veritabanı etkileşimi için ORM ve sürücü.
* **Alembic**: Veritabanı şema değişiklikleri (migrations).
* **PyJWT & pwdlib**: Güvenlik, kimlik doğrulama ve şifreleme.
* **pydantic-settings**: Çevresel değişken (Environment Variables) yönetimi.

## Kurulum ve Çalıştırma

### 1. Depoyu Klonlayın

```bash
git clone <repo-url>
cd task_management_app
```

### 2. Sanal Ortam (Virtual Environment) Oluşturun ve Aktifleştirin

```bash
python -m venv env
# Windows için:
env\Scripts\activate
# Linux/macOS için:
source env/bin/activate
```

### 3. Gerekli Paketleri Yükleyin

```bash
pip install -r requirements.txt
```

### 4. Çevresel Değişkenleri Ayarlayın

Projenin ana dizinindeki `.env.example` dosyasını baz alarak yeni bir `.env` dosyası oluşturun ve içerisindeki değişkenleri (örneğin veritabanı bağlantı URI'si ve secret key) kendi sisteminize göre doldurun.

```bash
cp .env.example .env
```

*.env dosyasındaki `DATABASE_URL` formatı genellikle şöyledir: `postgresql+psycopg://kullanici:sifre@localhost:5432/veritabani_adi`*

### 5. Veritabanı Migrasyonlarını Çalıştırın

Tabloları oluşturmak için Alembic migrasyonlarını çalıştırın:

```bash
alembic upgrade head
```

*(Not: `main.py` içerisinde `Base.metadata.create_all(engine)` bulunduğu için uygulama ilk çalıştığında da tablolar oluşabilir. Ancak değişikliklerin takibi için Alembic kullanımı önerilir.)*

### 6. Uygulamayı Başlatın

Uygulamayı geliştirme modunda çalıştırmak için:

```bash
fastapi dev main.py
```

Uygulamanız varsayılan olarak `http://127.0.0.1:8000` adresinde çalışacaktır.

## API Dokümantasyonu

Uygulama çalıştıktan sonra otomatik oluşturulan API dokümantasyonuna şu adreslerden erişebilirsiniz:

* **Swagger UI:** `http://127.0.0.1:8000/docs`
* **ReDoc:** `http://127.0.0.1:8000/redoc`

## Proje Yapısı

```
task_management_app/
│
├── src/
│   ├── tasks/         # Görev modeli, DTO'lar, Controller ve Router
│   ├── user/          # Kullanıcı işlemleri ve kimlik doğrulama
│   └── utils/         # Veritabanı bağlantısı, helper foksiyonları ve JWT ayarları
│
├── alembic/           # Veritabanı migrasyon ayarları
├── main.py            # FastAPI uygulamasının giriş noktası
├── requirements.txt   # Proje bağımlılıkları
├── alembic.ini        # Alembic konfigürasyon dosyası
└── .env               # Gizli çevresel değişkenler
```
