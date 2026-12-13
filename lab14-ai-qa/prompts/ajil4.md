# Ажил 4 — Synthetic өгөгдөл ба чанарын шалгалт

## 1. AI-ийн мэдээлэл

* AI хэрэгсэл: Gemini
* Загвар: Gemini (тодорхой хувилбарын нэр системээс ил гаргаагүй)
* Огноо: 2026-12-20

## 2. Prompt — Version 1

```text
Та программ хангамжийн чанарын баталгаа, тестийн инженер.
Өгөгдлийн чанарыг шалгах зориулалтаар бодит мэт боловч бүрэн зохиомол 20 хэрэглэгчийн мэдээлэл CSV форматаар үүсгэ.
CSV баганууд:
name,email,age,country,role
Шаардлага:
1. Яг 20 хэрэглэгчийн өгөгдөл үүсгэ.
2. Бодит хүний хувийн мэдээлэл (PII) агуулаагүй байна.
3. Бүх хэрэглэгчийн мэдээлэл бүрэн зохиомол байна.
4. И-мэйл хаягт example.com домэйн ашигла.
5. Эхний мөрөнд баганын нэрийг оруул.
6. Зөвхөн CSV форматаар хариул.
7. CSV өгөгдлөөс гадна нэмэлт тайлбар бичихгүй.

```

## 3. AI-ийн анхны хариулт

```csv
name,email,age,country,role
Ganbaatar Dorj,ganbaatar.dorj@example.com,29,Mongolia,QA Engineer
Anu-Ujin Bold,anuujin.bold@example.com,24,Mongolia,Junior Tester
Marcus Vance,marcus.vance@example.com,35,United States,Test Lead
Sofia Rossi,sofia.rossi@example.com,28,Italy,Automation Engineer
Hiroshi Sato,hiroshi.sato@example.com,32,Japan,Backend Developer
Lukas Weber,lukas.weber@example.com,37,Germany,DevOps Engineer
Amira Hassan,amira.hassan@example.com,27,Egypt,Frontend Developer
Daniel Kim,daniel.kim@example.com,30,South Korea,Product Manager
Camila Morales,camila.morales@example.com,26,Mexico,UX Designer
Viktor Novak,viktor.novak@example.com,40,Czech Republic,Security Engineer
Enkhjin Baatar,enkhjin.baatar@example.com,25,Mongolia,Performance Tester
Tsetsegee Purev,tsetsegee.purev@example.com,31,Mongolia,Business Analyst
Arjun Patel,arjun.patel@example.com,33,India,Data Engineer
Claire Martin,claire.martin@example.com,29,France,Software Developer
Jonas Berg,jonas.berg@example.com,38,Sweden,System Architect
Mei-Yu Lin,meiyu.lin@example.com,27,Taiwan,Database Administrator
Rafael Souza,rafael.souza@example.com,34,Brazil,Mobile Developer
Nadia Okafor,nadia.okafor@example.com,28,Nigeria,Project Manager
Tomasz Kowalski,tomasz.kowalski@example.com,36,Poland,Cloud Engineer
Temuulen Ganbold,temuulen.ganbold@example.com,23,Mongolia,QA Intern
```

## 4. Өгөгдлийн чанарын шалгалт

Эхний ээлжид check_data.py скриптийг AI ашиглахгүйгээр бие даан бичиж туршсан. Дараа нь AI-ийн тусламжтайгаар шалгалтын нөхцөлүүд болон алдаа боловсруулах хэсгийг сайжруулсан.

## 5. Туршилтын үр дүн

| Файл | Хэрэглэгчийн тоо | Илэрсэн асуудал | Үр дүн |
|---|---:|---:|---|
| users.csv | 20 | 0 | PASSED |
| users-bad.csv | 19 | 8 | FAILED |

## 6. Prompt сайжруулалт

AI-ийн анхны үүсгэсэн өгөгдөл чанарын бүх шалгалтыг амжилттай давсан. Иймээс prompt-ыг өөрчлөх болон өгөгдлийг дахин үүсгүүлэх шаардлага гараагүй.

Санаатай алдаатай өгөгдлийг тусад нь бэлтгэж шалгахад нийт найман асуудал илэрсэн. Энэ нь чанарын скрипт зөвхөн цэвэр өгөгдлийг хүлээн авахаас гадна алдаатай өгөгдлийг илрүүлэх чадвартайг баталсан.