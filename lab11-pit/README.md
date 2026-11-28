### Эхний хэмжилт

JaCoCo-ийн үр дүнгээр Line Coverage 100% (25/25),
Branch Coverage 38/41 гарсан.

Line Coverage 100% байгаа нь бүх мөрийг тест ажиллуулсан
гэсэн үг боловч тухайн мөрийн үр дүнг зөв шалгаж байна
гэсэн баталгаа биш юм. Иймээс Mutation Testing нь
тестийн assertion болон логикийн шалгалтын чанарыг
илүү нарийвчлан үнэлдэг.



## A. Амьд мутантуудыг ангилах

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
