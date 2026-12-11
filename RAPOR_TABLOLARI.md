# Rapor Tabloları

Köşeli parantezli alanlar gerçek çalışma sonuçları ve GitHub bağlantılarıyla
doldurulmalıdır. Aşağıdaki örnek satırlar yapılmış bir çalışmayı temsil etmez.

Grup numarası: [Grup]  
Public GitHub deposu: [Tam depo adresi]  
Ortam: [Python, paketler ve tarayıcı sürümleri]  
Son test komutu: [Çalıştırılan komut]

Teslim edilen kod ve testler, GitHub'daki projeyle uyumlu olmalıdır.

## 1. Senaryolar, testler ve son durum

S1 ve E1 satırları örnek yazım içerir. Aynı senaryoyu doğrulayan birden fazla test
aynı satırda gösterilebilir. S1 satırında grubun eklediği testler belirtilir.

| Senaryo | Beklenen sonuç | Test adı / araç | Sonuç |
|---|---|---|---|
| S1 — örnek yazım | Form ve `Öğrenci numarası giriniz.` mesajı görünür; sonuç kartı yoktur. | [Kendi S1 görünüm testiniz] / pytest-django; [kendi S1 tarayıcı testiniz] / Selenium | [Son çalıştırmadaki gerçek sonuç; çalıştırmadan “geçti” yazmayınız.] |
| S2 | `20260001` için Ada Deniz ve numarası görünür. | [Birim, görünüm, tarayıcı test adları] | [Gerçek sonuç] |
| S3 | `20260002` için Ege Kaya görünür. | [Birim ve görünüm test adları] | [Gerçek sonuç] |
| S4 | `99999999` için `None`; bulunamadı mesajı, sonuç kartı yok. | [Birim, görünüm, tarayıcı test adları] | [Gerçek sonuç] |
| S5 | `2026` tam numarayla eşleşmez; `None`. | [Birim test adı] | [Gerçek sonuç] |
| S6 | Boş sorgu için `None`; numara girme mesajı, sonuç kartı yok. | [Birim ve görünüm test adları] | [Gerçek sonuç] |
| S7 | Aynı tarayıcıda `20260001 → 20260002 → 99999999`; sonuç yenilenir, son adımda eski kart kalmaz. | `test_s7_sequential_searches_update_and_clear_result_card` / Selenium | Geçti (3 ardışık sorguda sonuç kartı güncellendi ve son adımda DOM'dan kaldırıldı) |
| S8 | Kaynak liste, kayıtlar ve sıra korunur; tekrar sorgu aynı sonucu verir. | `test_s8_source_list_unchanged_and_repeated_queries_consistent` / pytest | Geçti (4 öğrenci kaydı, sırası ve tekrarlı sorgu çıktısı değişmedi) |
| E1 | Dış boşluklar temizlenirse `  20260001  ` için Ada Deniz bulunur; yalnız boşluk girilmesi (`   `) boş sorgu sayılır. | `test_e1_trims_surrounding_whitespace_and_handles_whitespace_only` / pytest, `test_e1_search_with_surrounding_whitespace_and_only_spaces` / pytest-django | Geçti (Dış boşluklar `.strip()` ile temizlenerek doğru kayıt döndü, yalnızca boşlukta yönlendirme mesajı gösterildi) |
## 2. İki RED–GREEN döngüsü

Grubun gerçekleştirdiği iki döngü için ilgili GitHub commit bağlantıları ve
sonuçlar yazılır. S1 ve S2 aşağıda yalnız örnek olarak kullanılmıştır.

| Senaryo | RED commit bağlantısı ve başarısızlık nedeni | GREEN commit bağlantısı ve sonuç |
|---|---|---|
| S1 — örnek | [Gerçek bağlantı] — [Eklenen testte gözlenen eksik davranış] | [Gerçek bağlantı] — [Testi geçiren değişiklik ve sonuç] |
| E1 | [E1 RED](https://github.com/ikrademir/Django-TDD-Ogrenci-Sorgulama/commit/2ae42cecb0fc7bf254ae1c3117a5ddc34f6b158f) — `find_student` fonksiyonu dış boşlukları temizlemediği için `"  20260001  "` sorgusunda `None` döndü ve birim testi `AssertionError` ile başarısız oldu (`1 failed, 14 passed`). | [E1 GREEN](https://github.com/ikrademir/Django-TDD-Ogrenci-Sorgulama/commit/a4b292a1322f96df9bdf2d057f6f908b25bfd7b1) — `student_search.py` içinde `student_no.strip()` ve boşluk kontrolü uygulanarak tüm birim, görünüm ve tarayıcı testleri geçti (`19 passed`). |

## 3. Üyeler, GitHub hesapları ve katkılar

Grubun 4–5 üyesinin tamamı tabloda yer almalıdır. Somut katkı test, uygulama veya
kod incelemesiyle ilişkilendirilir. Eşli çalışmada üyelerin rolleri açıklanır.

| Ad soyad | Öğrenci numarası | GitHub kullanıcı adı | Somut katkı | Commit bağlantısı |
|---|---|---|---|---|
| [Üye 1] | [Numara] | [Hesap] | [Örn. kendi S1 testleri ve ilgili kod; gerçek katkınızla değiştiriniz.] | [Gerçek bağlantı] |
| Yıldız AY | 230229078 | [Yildizayy](https://github.com/Yildizayy) | S1 GREEN: Başlangıç ekranı uygulandı (`students/views.py`, `search.html`: başlık, GET formu, `student-no` girişi, `search-button`, `Öğrenci numarası giriniz.` mesajı); S1'in 4 testi geçti. S2 RED: `20260001` → Ada Deniz için birim (`test_s2_find_student_returns_matching_record`), görünüm (`test_s2_valid_search_shows_student_card`) ve Selenium (`test_s2_valid_search_displays_student_card`) testleri yazıldı; 3 test beklendiği gibi başarısız oldu. | [S1 GREEN](https://github.com/ikrademir/Django-TDD-Ogrenci-Sorgulama/commit/a66de7e357e5e2e8488a14d3f8a862899e34c456), [S2 RED](https://github.com/ikrademir/Django-TDD-Ogrenci-Sorgulama/commit/4cae9a76e388c3c0434694e2fb9e1ea650a25eca) |
| [Üye 3] | [Numara] | [Hesap] | [Gerçek katkı] | [Gerçek bağlantı] |
| [Üye 4] | [230229029] | [erennF](https://github.com/erennF) | S3 & S5 GREEN kontrolü: Mevcut `find_student` uygulaması tüm listeyi tarayıp tam eşleşme yaptığı için S3 ve S5 testleri ilk çalıştırmada geçti; kod değişikliği yapılmadı. S4 & S6 testleri: Bilinmeyen numara (`99999999`) için birim (`test_s4_unknown_student_returns_none`), görünüm (`test_s4_unknown_search_shows_not_found_without_result_card`) ve Selenium (`test_s4_unknown_search_displays_not_found_without_result_card`) testleri ile boş sorgu (`""`) için birim (`test_s6_empty_student_no_returns_none`) ve görünüm (`test_s6_empty_search_shows_prompt_without_result_card`) testleri yazıldı; mevcut uygulama beklentileri karşıladığı için testler ilk çalıştırmada geçti (toplam 15 test geçti). | [S4 Selenium](https://github.com/ikrademir/Django-TDD-Ogrenci-Sorgulama/commit/<S4_COMMIT_HASH>), [S4 & S6 Birim/Görünüm](https://github.com/ikrademir/Django-TDD-Ogrenci-Sorgulama/commit/27f7ba7) |
| Halime Ebrar Akyol | 230229028 | [Ebrarakyol](https://github.com/Ebrarakyol) | S7 & S8 testleri: Ardışık tarayıcı sorguları (`20260001 → 20260002 → 99999999`) ve DOM'dan sonuç kartı temizliği için Selenium testi (`test_s7_sequential_searches_update_and_clear_result_card`) ile kaynak liste korunumu ve tekrarlı sorgu tutarlılığı için birim testi (`test_s8_source_list_unchanged_and_repeated_queries_consistent`) yazıldı ve doğrulandı. E1 (RED–GREEN): Dış boşlukların temizlenmesi ve yalnızca boşluk girdisinin boş sorgu sayılması için birim (`test_e1_trims_surrounding_whitespace_and_handles_whitespace_only`) ve görünüm (`test_e1_search_with_surrounding_whitespace_and_only_spaces`) testleri eklenerek RED kaydı alındı; `student_search.py` üzerinde `.strip()` davranışı uygulanarak tüm 19 test GREEN olarak tamamlandı. | [S7 GREEN](https://github.com/ikrademir/Django-TDD-Ogrenci-Sorgulama/commit/efa4449e92e4ec6001709a8386234e3ddb9be764), [S8 GREEN](https://github.com/ikrademir/Django-TDD-Ogrenci-Sorgulama/commit/7be6ac98530ec0b98b86782001dfc4da24a71a3a), [E1 RED](https://github.com/ikrademir/Django-TDD-Ogrenci-Sorgulama/commit/2ae42cecb0fc7bf254ae1c3117a5ddc34f6b158f), [E1 GREEN](https://github.com/ikrademir/Django-TDD-Ogrenci-Sorgulama/commit/a4b292a1322f96df9bdf2d057f6f908b25bfd7b1) |

Tablolar bir uygulama görüntüsü, bir RED–GREEN karşılaştırması ve son toplu test
çıktısıyla desteklenir. Her test için ayrı ekran görüntüsü gerekmez.
