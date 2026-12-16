# Ажил 2 — AI Test Generation

## Туршилт 1 — Specification-based testing

### AI хэрэгсэл
- AI tool: ChatGPT
- Model: GPT-6.2
- Date: 2026-12-14

### Загвар
Өмнөх чатад ашигласан загвар баталгаажаагүй.

### Огноо
2026-12-12 — тест боловсруулсан огноо.

### Prompt
validators.py файлын docstring дахь бизнесийн
шаардлагад үндэслэн pytest тест боловсруулах.
Одоогийн хэрэгжүүлэлтийг зөв гэж үзэхгүйгээр
спецификацийн дагуу хүлээгдэх үр дүнг тодорхойлох.

Тайлбар: Энэ нь анхны prompt-ийн агуулгын хураангуй.

### AI-ийн хариултын хураангуй

AI нь is_valid_email() болон password_strength()
функцүүдийн спецификацийг шинжилсэн.

Анхны хариултад 15 тестийн тохиолдол санал болгосон.

- Email validation: 9 тест
- Password strength: 6 тест

Дараах гурван үндсэн кодын зөрүүг тодорхойлсон.

1. Олон @ тэмдэгтийг зөвшөөрдөг.
2. Local part хоосон байхад зөвшөөрдөг.
3. Домэйнд цэг байхгүй байхад зөвшөөрдөг.

Эцсийн tests_ai/test_validators.py файлд
28 тестийн тохиолдол бүртгэгдсэн.

### Эцсийн тестийн бодит үр дүн

- Нийт: 28
- Засварын өмнө: 21 passed, 7 failed
- Засварын дараа: 28 passed
- Илэрсэн үндсэн кодын зөрүү: 3

### Кодын засвар

- email.count("@") != 1 нөхцөлийг нэмсэн.
- Local part хоосон эсэхийг шалгасан.
- Домэйнд цэг байгаа эсэхийг шалгасан.
- test.com домэйны хоригийг хадгалсан.

## Туршилт 2 — Code-only testing

### AI хэрэгсэл
ChatGPT

### Загвар
Шинэ чатад ашигласан загвар баталгаажаагүй.

### Огноо
2026-12-20

### Prompt

Та программ хангамжийн чанарын баталгаа,
тестийн инженер.

Дараах Python кодод үндэслэн pytest тест боловсруул.

Шаардлага:

1. Хоёр функцийг бүрэн тестлэх.
2. Positive, Negative, Boundary тестүүд бичих.
3. Зөвхөн өгөгдсөн кодод үндэслэх.
4. Тест бүрийн зорилго, оролт, хүлээгдэх үр дүнг
   тайлбарлах.
5. Эх кодыг өөрчлөхгүй.
6. from validators import is_valid_email,
   password_strength ашиглах.
7. Бүтэн Python тестийн код гаргах.

Өгсөн код:

    def is_valid_email(email):
        if "@" not in email:
            return False
        if email.endswith("@test.com"):
            return False
        return True

    def password_strength(pw):
        if len(pw) < 8:
            return "weak"
        has_digit = any(c.isdigit() for c in pw)
        has_alpha = any(c.isalpha() for c in pw)
        if has_digit and has_alpha:
            return "strong"
        return "medium"

### AI-ийн хариултын хураангуй

AI нь зөвхөн кодын бодит хэрэгжүүлэлтэд үндэслэн
нийт 20 тестийн тохиолдол боловсруулсан.

- is_valid_email(): 10 тест
- password_strength(): 10 тест

### Email тестүүд

| ID | Оролт | Хүлээгдэх үр дүн |
|---|---|---|
| E01 | user@gmail.com | True |
| E02 | abc@company.mn | True |
| E03 | user@@gmail.com | True |
| E04 | @gmail.com | True |
| E05 | user@gmail.com. | True |
| E06 | usergmail.com | False |
| E07 | user@test.com | False |
| E08 | @test.com | False |
| E09 | @ | True |
| E10 | a@b | True |

### Password тестүүд

| ID | Оролт | Хүлээгдэх үр дүн |
|---|---|---|
| P01 | Abc12345 | strong |
| P02 | Password123 | strong |
| P03 | abcdefgh | medium |
| P04 | 12345678 | medium |
| P05 | !!!!!!!! | medium |
| P06 | abc1234 | weak |
| P07 | 1234567 | weak |
| P08 | Abc1234 | weak |
| P09 | Abc12345 | strong |
| P10 | Хоосон string | weak |

### AI-ийн үүсгэсэн тестийн код

tests_ai_code_only/test_validators.py файлд хадгалсан.

Тестийн оролт болон хүлээгдэх үр дүнг
өөрчлөөгүй. Зөвхөн тайлбаруудыг товчилсон.

### Харьцуулалт

Specification-based тест нь бизнесийн шаардлагад
үндэслэн кодын зөрүүг илрүүлсэн.

Code-only тест нь одоогийн хэрэгжүүлэлтэд
үндэслэсэн тул олон @ тэмдэгтэй, local part
хоосон, домэйнд цэггүй и-мэйлийг зөвшөөрсөн.

Энэ нь AI-д бизнесийн спецификаци өгөх нь
тестийн чанарт чухал нөлөөтэйг харуулж байна.