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

Mevcut sürümde mesaj sınıflandırması kural tabanlı olarak gerçekleştirilm