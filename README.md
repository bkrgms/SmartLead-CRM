# SmartLead CRM

SmartLead CRM, Instagram ve WhatsApp üzerinden gelen müşteri mesajlarının tek bir panel üzerinden yönetilmesini sağlayan bir CRM prototipidir.

Bu projeyi, sosyal medya üzerinden müşteri iletişimi yürüten işletmelerin mesaj takibi ve müşteri taleplerinin yönetimi gibi süreçlerini kolaylaştırmak amacıyla geliştirdim.

Gelen mesajlar backend tarafından işlenir, veritabanına kaydedilir ve içeriklerine göre kategorilere ayrılarak yönetim panelinde gösterilir.

## Proje Özellikleri

- Instagram ve WhatsApp mesajlarının simüle edilmesi
- Müşteri ve mesaj bilgilerinin veritabanına kaydedilmesi
- Mesajların içeriklerine göre otomatik kategorize edilmesi
- Tekrarlanan mesaj kayıtlarının engellenmesi
- Mesaj durumlarının güncellenmesi ve filtrelenmesi
- Yönetim paneli üzerinden mesaj istatistiklerinin görüntülenmesi
- Swagger UI üzerinden API işlemlerinin test edilmesi
- Otomatik backend testleri

## Kullanılan Teknolojiler

| Teknoloji | Kullanım amacı |
|---|---|
| Python | Backend geliştirme |
| FastAPI | REST API geliştirme |
| SQLite | Veritabanı yönetimi |
| Pydantic | Veri doğrulama |
| JavaScript | API iletişimi ve dinamik arayüz |
| HTML & CSS | Kullanıcı arayüzü |
| Swagger | API dokümantasyonu ve test |
| Unittest | Otomatik testler |

## Sistem Nasıl Çalışıyor?

1. Instagram veya WhatsApp üzerinden gelen bir mesaj simüle edilir.
2. Mesaj, webhook endpoint'i üzerinden backend'e iletilir.
3. Gelen JSON verisi doğrulanır.
4. Mesajın içeriğine göre talep kategorisi belirlenir.
5. Müşteri ve mesaj bilgileri veritabanına kaydedilir.
6. Kaydedilen mesaj yönetim panelinde görüntülenir.
7. Kullanıcı, mesajın işlem durumunu güncelleyebilir.

Aynı mesajın birden fazla kez gönderilmesi durumunda veritabanında yeni bir kayıt oluşturulmaz. Bunun için mesaj kimliği ve kanal bilgisi kullanılarak tekrar kontrolü yapılır.

## Mesaj Kategorileri

- Fiyat bilgisi
- Randevu
- Evrak ve belge
- Başvuru
- Diğer

Mevcut sürümde mesaj sınıflandırması kural tabanlı olarak gerçekleştirilmektedir. İlerleyen aşamalarda bu yapının LLM entegrasyonu ile geliştirilmesi planlanmaktadır.

## API Endpoint'leri

| Metot | Endpoint | Açıklama |
|---|---|---|
| POST | `/webhooks/demo` | Yeni müşteri mesajı alır. |
| GET | `/api/messages` | Kaydedilen mesajları listeler. |
| PATCH | `/api/messages/{message_id}/status` | Mesaj durumunu günceller. |

API dokümantasyonuna uygulama çalıştırıldıktan sonra `/docs` adresinden erişilebilir.

## Veritabanı

Projede SQLite kullanılmıştır. Veritabanı iki temel tablodan oluşmaktadır:

- `customers`: Müşteri bilgilerini saklar.
- `messages`: Mesaj içeriğini, kategorisini, kanalını ve işlem durumunu saklar.

Bir müşteri birden fazla mesaj gönderebildiği için tablolar arasında bire çok (One-to-Many) ilişki bulunmaktadır.

## Projenin Çalıştırılması

Python 3.10 veya üzeri gereklidir.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m uvicorn app:app --reload
```

Uygulama adresi:

http://127.0.0.1:8000

Swagger API dokümantasyonu:

http://127.0.0.1:8000/docs

Veritabanı uygulama başlatıldığında otomatik olarak oluşturulur.

## Testler

Mesaj kaydetme, tekrar eden mesajların kontrolü, veri doğrulama ve durum güncelleme gibi işlemler için otomatik testler bulunmaktadır.

Testleri çalıştırmak için:

```bash
python -m unittest discover -s tests -v
```

## Geliştirilmesi Planlanan Özellikler

- OpenAI API ve LLM entegrasyonu
- Yapay zekâ destekli müşteri mesaj analizi
- Otomatik cevap önerileri
- Instagram Messaging API entegrasyonu
- WhatsApp Business API entegrasyonu
- AI Agent ve iş akışı otomasyonları
- Müşteri temsilcisi atama ve görev takibi
- PostgreSQL desteği
- Kullanıcı girişi ve yetkilendirme

## Projenin Mevcut Durumu

Proje şu anda yerel ortamda çalışan bir prototiptir. Gerçek Instagram veya WhatsApp hesaplarına bağlı değildir. Mesajlar, sosyal medya entegrasyonunun çalışma mantığını göstermek amacıyla simüle edilmektedir.

Projenin temel amacı, müşteri mesajlarının alınmasından yönetim panelinde görüntülenmesine kadar olan süreci uçtan uca geliştirmek ve ileride yapay zekâ destekli otomasyonların eklenebileceği bir altyapı oluşturmaktır.