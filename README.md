# Subdomain Scanner

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Tool](https://img.shields.io/badge/Type-Subdomain_Scanner-black)
![Status](https://img.shields.io/badge/Status-Active-green)

Python ile yazdığım basit bir subdomain scanner.

Verdiğin domain için olası alt domainleri dener ve çalışanları bulur.

---

## nasıl kullanılır

önce klasöre gir:

```bash
cd Desktop
```

sonra çalıştır:

```bash
python subdomain_scanner.py -d example.com
```

---

## parametreler

```bash
-d  hedef domain (zorunlu)
-w  wordlist dosyası
-t  thread sayısı (default 20)
--timeout  istek süresi (default 3)
```

---

## örnek kullanım

```bash
python subdomain_scanner.py -d google.com --threads 50
```

---

## ne yapıyor

* wordlistteki subdomainleri dener
* dns kontrolü yapar
* çalışanları listeler

---

## örnek çıktı

```
[+] admin.example.com (200)
[+] api.example.com (403)
```

---

## not

öğrenmek için yaptım, rastgele sitelerde kullanma 👍

---

github: https://github.com/dorukcodes
