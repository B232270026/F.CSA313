# Lab 11 — Mutation Testing (PIT)

## Оюутны мэдээлэл

- **Овог, нэр:** Б.Энхжин
- **Оюутны код:** `B232270026`
- **Лаборатори:** Lab 11 — Mutation Testing
- **Ашигласан хэрэгсэл:** Java, Maven, JUnit 5, JaCoCo, PIT

## 1. Орчны мэдээлэл

Лабораторийн ажлыг Java 17 target тохиргоотой Maven төслийн орчинд гүйцэтгэсэн.

Хувилбарын мэдээллийг дараах командаар шалгасан.

```bash
java -version
mvn -version
```

**Java хувилбарын гаралт:**

```text
openjdk version "21.0.13" 2026-10-20
OpenJDK Runtime Environment (build 21.0.13+9-1-deb13u2-Debian)
OpenJDK 64-Bit Server VM (build 21.0.13+9-1-deb13u2-Debian, mixed mode, sharing)
```

**Maven хувилбарын гаралт:**

```text
[1mApache Maven 3.9.9[m
Maven home: /usr/share/maven
Java version: 21.0.13, vendor: Debian, runtime: /usr/lib/jvm/java-21-openjdk-amd64
Default locale: en_US, platform encoding: UTF-8
OS name: "linux", version: "6.12.117+deb13-amd64", arch: "amd64", family: "unix"
```

## 2. Лабораторийн ажлын зорилго

Энэхүү лабораторийн ажлаар тестийн багцын чанарыг Mutation Testing аргаар үнэлэх, PIT хэрэгслийг ашиглан эх кодод зориудаар жижиг өөрчлөлт оруулсан мутантуудыг тестүүд илрүүлж байгаа эсэхийг шалгах зорилготой.

Ажлын хүрээнд:
- JaCoCo ашиглан Line болон Branch Coverage хэмжих.
- PIT ашиглан мутаци үүсгэж, KILLED болон SURVIVED үр дүнг шинжлэх.
- Сул assertion-уудыг тодорхой утга шалгадаг assertion болгон сайжруулах.
- Зааг утгын тестүүд нэмэх.
- Гараар мутант үүсгэж тестийн үр дүнг шалгах.
- Equivalent mutant-ийн жишээ гаргаж тайлбарлах.

## 3. Эхний хэмжилт

### 3.1 JaCoCo - Code Coverage
JaCoCo-ийн үр дүнгээр Line Coverage 100% (25/25),
Branch Coverage 38/41 гарсан.

Line Coverage 100% байгаа нь бүх мөрийг тест ажиллуулсан
гэсэн үг боловч тухайн мөрийн үр дүнг зөв шалгаж байна
гэсэн баталгаа биш юм. Иймээс Mutation Testing нь
тестийн assertion болон логикийн шалгалтын чанарыг
илүү нарийвчлан үнэлдэг.

**JaCoCo тайлангийн зураг:**

`screenshots/jacoco-start.png`

### 3.2 PIT — Эхний Mutation Testing
Эхний PIT үр дүн:

| Үзүүлэлт | Үр дүн |
|---|---:|
| Generated Mutations | 63 |
| Killed | 17 |
| Survived | 46 |
| Mutation Coverage | 27% |
| Test Strength | 27% |
| Line Coverage | 100% |


JaCoCo-ийн Line Coverage 100% байсан ч PIT-ийн Mutation Coverage ердөө 27% гарсан. Энэ нь кодын бүх мөрийг ажиллуулсан боловч тухайн мөрүүдийн логик өөрчлөгдөхөд тестүүд алдааг илрүүлэх чадвар хангалтгүй байсныг харуулж байна. Иймээс зөвхөн кодын хамралтаар тестийн чанарыг бүрэн үнэлэх боломжгүй.

**Эхний PIT тайлангийн зураг:**

`screenshots/pit-start.png`

## 4. Хэсэг A - Амьд мутантуудыг ангилах

Эхний PIT шинжилгээгээр нийт 63 мутант үүссэнээс 17 нь KILLED,
46 нь SURVIVED болсон. Mutation Coverage 27%, Line Coverage
100% (25/25) байв.

PIT тайлангийн SURVIVED мутантуудыг мөр болон мутацийн төрлөөр
нь бүлэглэн шинжилж, дараах байдлаар ангилав.

| Мөр | Мутаци (PIT-ийн тайлбар) | Тоо | Ангилал | Арга хэмжээ |
|---:|---|---:|---|---|
| 20 | changed conditional boundary | 2 | Тест дутуу | 0 болон 100 онооны заагийг шалгах |
| 23 | replaced return value with ""; changed conditional boundary; removed conditional (true/false) | 4 | Тест дутуу | 90 зааг болон A үнэлгээг шалгах |
| 24 | removed conditional (true/false); changed conditional boundary; replaced return value with "" | 4 | Тест дутуу | 80 зааг болон B үнэлгээг шалгах |
| 25 | removed conditional (true/false); replaced return value with ""; changed conditional boundary | 4 | Тест дутуу | 70 зааг болон C үнэлгээг шалгах |
| 26 | removed conditional (false/true); replaced return value with ""; changed conditional boundary | 4 | Тест дутуу | 60 зааг болон D үнэлгээг шалгах |
| 27 | replaced return value with "" | 1 | Тест дутуу | F үнэлгээг шалгах |
| 36 | Changed switch default to be first case | 1 | Тест дутуу | F үнэлгээний GPA-г шалгах |
| 38 | Replaced double addition with subtraction | 1 | Тест дутуу | C үнэлгээний GPA тооцооллыг шалгах |
| 40 | Replaced double addition with subtraction | 1 | Тест дутуу | D үнэлгээний GPA тооцооллыг шалгах |
| 44 | replaced double return with 0.0d | 1 | Тест дутуу | GPA-ийн яг утгыг шалгах |
| 48 | changed conditional boundary (2); removed conditional (true) | 3 | Тест дутуу | GPA болон credits-ийн хязгаарыг шалгах |
| 51 | removed conditional (equality check true/false) | 2 | Тест дутуу | hasViolation-ийн хоёр төлөвийг шалгах |
| 52 | replaced int return with 0; changed conditional boundary (2); removed conditional (true ×2, false ×2) | 7 | Тест дутуу | 3.8 GPA, 15 credits босгыг шалгах |
| 53 | replaced int return with 0; changed conditional boundary (2); removed conditional (true ×2, false ×2) | 7 | Тест дутуу | 3.4 GPA, 12 credits босгыг шалгах |
| 54 | replaced int return with 0; changed conditional boundary; removed conditional (true/false) | 4 | Тест дутуу | 3.0 GPA босгыг шалгах |
| **Нийт** | | **46** | | |

### Ангиллын үндэслэл

- **Changed conditional boundary:** Харьцуулалтын зааг өөрчлөгдөхөд бодит үр дүн өөрчлөгдөх боломжтой тул заагийн тест дутуу.
- **Removed conditional:** Нөхцөлийг арилгах эсвэл өөрчлөхөд програмын гүйцэтгэл өөрчлөгдөх боломжтой тул тухайн нөхцөлийг шалгах тест дутуу.
- **Replaced return value:** Буруу утга буцаасан ч одоогийн сул assertion-ууд алдааг илрүүлэхгүй тул яг утгыг шалгах тест дутуу.
- **Changed switch default:** F үнэлгээний GPA буруу тооцогдох боломжтой тул тухайн салааны үр дүнг шалгах тест дутуу.
- **Replaced double addition with subtraction:** GPA-ийн тооцоолол өөрчлөгдөж байгаа тул зөв дундаж утгыг шалгах тест дутуу.

Энэ шинжилгээгээр 46 SURVIVED мутантыг тестийн хамрах хүрээ болон
assertion-ийн сул талтай холбоотой гэж ангилсан. Equivalent гэж
баттай үзэх мутант илрээгүй.

## 5. Хэсэг B — Тестүүдийг сайжруулах

### 5.1 B1 — Assertion-уудыг хүчтэй болгох

Эхний тестүүдэд ашигласан сул шалгалтуудыг тодорхой үр дүн шалгадаг `assertEquals` болгон өөрчилсөн.

B1-ийн PIT үр дүн:

| Үзүүлэлт | Үр дүн |
|---|---:|
| Generated Mutations | 63 |
| Killed | 45 |
| Survived | 18 |
| Mutation Coverage | 71% |
| Test Strength | 71% |
| Line Coverage | 100% |

Эхний 27%-ийн Mutation Coverage B1-ийн дараа 71% болсон. Тодорхой утгыг шалгадаг assertion-ууд нь буруу буцаах утга болон логикийн өөрчлөлтийг илрүүлэх чадварыг нэмэгдүүлсэн.

Үр дүн: `results/pit-B1.txt`

### 5.2 B2 — Зааг утгын тестүүд нэмэх
B2-ийн анхны хэмжилтийн үр дүн:

| Үзүүлэлт | Үр дүн |
|---|---:|
| Generated Mutations | 63 |
| Killed | 61 |
| Survived | 2 |
| Mutation Coverage | 97% |
| Test Strength | 97% |
| Line Coverage | 100% |

Энэ хэмжилтээр 48 болон 53-р мөрөнд хоёр мутант амьд үлдсэн. Иймээс GPA болон кредитийн нөхцөлүүдийг тус тусад нь шалгах нэмэлт тестүүд оруулсан.

**B2-ийн эцсийн дахин хэмжилтийн үр дүн:**

| Үзүүлэлт | Үр дүн |
|---|---:|
| Generated Mutations | 63 |
| Killed | 63 |
| Survived | 0 |
| Mutation Coverage | 100% |
| Test Strength | 100% |
| Line Coverage | 100% |

Нэмэлт тестүүдийн дараа өмнө нь амьд үлдсэн хоёр мутант KILLED болсон. Ингэснээр нийт 63 мутациас 63-ыг тестүүд илрүүлж, Mutation Coverage болон Test Strength 100% болсон.

## 6. Хэсэг C — Гараар мутант үүсгэх
### 6.1 C1 — Гараар үүсгэсэн мутант

`ScholarshipCalculator.java` файлын `scholarship()` method доторх:

```java
if (gpa >= 3.8 && credits >= 15) return 100;
```

нөхцөлийг гараар:

```java
if (gpa > 3.8 && credits >= 15) return 100;
```

болгон өөрчилсөн.

Дараа нь дараах командаар тестийг ажиллуулсан.

```bash
mvn test 2>&1 | tee results/mvn-test-manual-mutant.txt
```

Тестийн үр дүн:

| Үзүүлэлт | Үр дүн |
|---|---:|
| Tests run | 10 |
| Failures | 1 |
| Errors | 0 |
| Skipped | 0 |

Унасан тест:

```text
ScholarshipCalculatorTest.scholarship_boundaryValues
```

Алдааны мэдээлэл:

```text
expected: <100> but was: <70>
```

Алдаа гарсан мөр:

```text
ScholarshipCalculatorTest.java:113
```

`3.8` GPA, `15` кредитийн үед 100%-ийн тэтгэлэг олгох ёстой боловч нөхцөлийг `>` болгон өөрчилснөөр 70% буцаасан. Энэ нь зааг утгын тест буруу нөхцөлийг илрүүлж чадсаныг харуулсан.

Туршилтын дараа эх кодыг дараах командаар сэргээсэн.

```bash
git restore src/main
```

Мутацитай кодыг commit хийгээгүй.

### 6.2 C2 — Equivalent Mutant

`gpa()` method доторх:

```java
double total = 0;
```

гэсэн мөрийг түр хугацаанд:

```java
double total = 0.0;
```

болгон өөрчилсөн.

Дараа нь `mvn test` командаар тестүүдийг ажиллуулсан.

Үр дүн:

```text
Tests run: 10, Failures: 0, Errors: 0, Skipped: 0
BUILD SUCCESS
```

Энэ нь equivalent mutant-ийн жишээ юм. Учир нь `0` болон `0.0` нь `double` төрөлд ижил тоон утгыг илэрхийлдэг тул програмын ажиллагаа, буцаах үр дүн өөрчлөгдөхгүй. Иймээс одоогийн тестүүд эх кодын энэ хоёр хувилбарыг ялгаж илрүүлэх боломжгүй.

Туршилтын дараа эх кодыг сэргээсэн.

## 7. Хэмжилтийн ерөнхий харьцуулалт

| Үзүүлэлт | Эхний PIT | B1 | B2 эцсийн |
|---|---:|---:|---:|
| Generated | 63 | 63 | 63 |
| Killed | 17 | 45 | 63 |
| Survived | 46 | 18 | 0 |
| Mutation Coverage | 27% | 71% | 100% |
| Test Strength | 27% | 71% | 100% |
| Line Coverage | 100% | 100% | 100% |

## 8. Дүгнэлт

Энэхүү лабораторийн ажлаар JaCoCo болон PIT хэрэгслийг ашиглан тестийн хамралт болон тестийн чанарыг үнэлж сурлаа. Line Coverage 100% байсан ч эхний Mutation Coverage 27% гарсан нь кодын мөрүүдийг ажиллуулах нь логикийн алдааг илрүүлэх чадварыг баталгаажуулдаггүйг харуулсан. Сул assertion-уудыг тодорхой утга шалгадаг болгон өөрчилснөөр Mutation Coverage 71% болсон. Дараа нь зааг утгын тестүүд нэмснээр эцсийн Mutation Coverage болон Test Strength 100%-д хүрсэн. Гараар үүсгэсэн мутантын туршилтаар `>=` нөхцөлийг `>` болгон өөрчилсөн алдааг boundary тест илрүүлж чадсан. Харин equivalent mutant нь кодын бичиглэл өөрчлөгдсөн ч програмын үр дүн өөрчлөгдөхгүй тохиолдол байдгийг харуулсан. AI-аар тест үүсгэсэн тохиолдолд тестүүд зөвхөн ажиллаж байгаа эсэхээр нь бус, мутаци илрүүлэх чадвараар нь үнэлэх шаардлагатай. Иймээс Mutation Testing нь тестийн багцын бодит үр нөлөөг шалгах чухал арга юм.

## 9. AI ашигласан тухай

Лабораторийн ажлыг гүйцэтгэх явцад AI хэрэгслийг Mutation Testing-ийн ойлголт, PIT тайлангийн үр дүн болон тестийн хамрах хүрээг ойлгоход туслах зорилгоор ашигласан. Мөн README.md файлын бүтэц, тайлбарыг боловсруулахад дэмжлэг авсан. Санал болгосон мэдээлэл, тайлбаруудыг төслийн код болон бодитоор ажиллуулсан Maven, PIT тестийн үр дүнтэй тулган шалгаж, шаардлагатай засваруудыг хийсэн. Тестийн код болон эцсийн үр дүнг өөрийн орчинд ажиллуулж баталгаажуулсан.