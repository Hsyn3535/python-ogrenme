-- Çiftlik SQL alıştırması 1 (SQLBolt 1-5 tekrarı) - 24.11.2026

-- KURULUM (sqliteonline.com'da bir kez çalıştır)
CREATE TABLE inekler (
    kupe TEXT,
    ad TEXT,
    irk TEXT,
    dogum_yili INTEGER,
    gunluk_sut REAL,
    ahir TEXT
);

INSERT INTO inekler VALUES
('TR35-0157', 'Sarıkız', 'Holstein', 2019, 28.5, 'A'),
('TR35-0212', 'Benekli', 'Holstein', 2020, 31.0, 'A'),
('TR35-0233', 'Karaca', 'Simental', 2018, 19.5, 'B'),
('TR35-0248', 'Papatya', 'Jersey', 2021, 22.0, 'A'),
('TR35-0301', 'Menekşe', 'Holstein', 2017, 14.0, 'B'),
('TR35-0317', 'Kınalı', 'Montofon', 2019, 24.5, 'B'),
('TR35-0322', 'Yıldız', 'Holstein', 2022, 33.5, 'A'),
('TR35-0345', 'Boncuk', 'Simental', 2020, 21.0, 'B'),
('TR35-0357', 'Gülizar', 'Jersey', 2018, 12.5, 'A'),
('TR35-0402', 'Alaca', 'Holstein', 2021, 26.0, 'B'),
('TR35-0418', 'Ceylan', 'Montofon', 2016, 11.0, 'B'),
('TR35-0457', 'Nazlı', 'Simental', 2022, 18.0, 'A');

-- Soru 1: Bütün ineklerin adını ve günlük sütünü getir.
-- Beklenen: 12 satır, ilki Sarıkız 28.5
SELECT ad, gunluk_sut FROM inekler;

-- Soru 2: Sadece Holstein ırkı ineklerin adı ve günlük sütü.
-- Beklenen (5 satır): Sarıkız 28.5 / Benekli 31 / Menekşe 14 / Yıldız 33.5 / Alaca 26
SELECT ad,gunluk_sut FROM inekler
WHERE irk = 'Holstein';

-- Soru 3: Günlük sütü 20 ile 25 litre arasında olan inekler (ad, süt).
-- Beklenen (3 satır): Papatya 22 / Kınalı 24.5 / Boncuk 21
SELECT ad,gunluk_sut FROM inekler
WHERE gunluk_sut BETWEEN 20 AND 25;

-- Soru 4: Sağımda dikkat: günlük sütü 15 litrenin altında olanlar, en düşükten başlayarak.
-- Beklenen: Ceylan 11 / Gülizar 12.5 / Menekşe 14
SELECT ad,gunluk_sut FROM inekler
WHERE gunluk_sut < 15
ORDER BY gunluk_sut ASC;

-- Soru 5: Çiftlikte hangi ırklar var? Tekrarsız ve alfabetik.
-- Beklenen: Holstein / Jersey / Montofon / Simental
SELECT DISTINCT irk  FROM inekler
ORDER BY irk ASC; 

-- Soru 6: En çok süt veren 3 inek (ad, süt).
-- Beklenen: Yıldız 33.5 / Benekli 31 / Sarıkız 28.5
SELECT ad,gunluk_sut FROM inekler
ORDER BY gunluk_sut DESC
LIMIT 3;

-- Soru 7: Süt sıralamasında 4., 5. ve 6. sıradaki inekler.
-- Beklenen: Alaca 26 / Kınalı 24.5 / Papatya 22
SELECT ad,gunluk_sut FROM inekler
ORDER BY gunluk_sut DESC
LIMIT 3 OFFSET 3;

-- Soru 8: B ahırındaki, Holstein OLMAYAN inekler (ad, ırk).
-- Beklenen (4 satır): Karaca Simental / Kınalı Montofon / Boncuk Simental / Ceylan Montofon
SELECT ad,irk FROM inekler
WHERE ahir = 'B' AND NOT irk = 'Holstein';

-- Soru 9: Bir ineğin küpesinin sadece son iki hanesini okuyabildin: 57.
-- Hangi inekler olabilir? (küpe, ad)
-- Beklenen: TR35-0157 Sarıkız / TR35-0357 Gülizar / TR35-0457 Nazlı
SELECT kupe, ad FROM inekler
WHERE kupe LIKE '%57';