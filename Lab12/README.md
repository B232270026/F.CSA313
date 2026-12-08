# Lab 12: Загварт суурилсан тест ба мини model checker

## Оюутны мэдээлэл

- **Овог, нэр:** Б.Энхжин
- **Оюутны код:** `B232270026`
- **Лаборатори:** Lab 12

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
␛[1mApache Maven 3.9.9␛[m
Maven home: /usr/share/maven
Java version: 21.0.13, vendor: Debian, runtime: /usr/lib/jvm/java-21-openjdk-amd64
Default locale: en_US, platform encoding: UTF-8
OS name: "linux", version: "6.12.117+deb13-amd64", arch: "amd64", family: "unix"
```

## 2. Лабораторийн ажлын if (gumballs > 0) {
    hasCoin = false;
    state = State.IDLE;
} else {
    hasCoin = false;
    state = State.SOLD_OUT;
}зорилго
Энэхүү лабораторийн ажлаар төлөвийн машин (Finite State Machine – FSM)-ийг загварчлах, загвараас тест үүсгэх болон хязгаарлагдмал гүнтэй бүрэн хайлт (Bounded Model Checking) ашиглан системийн инвариантуудыг шалгах зорилготой.

Бохь зарагч машины жишээн дээр төлөвүүд болон үйл явдлуудын шилжилтийг тодорхойлж, шилжилт бүрийг JUnit тестээр шалгана. Үүний дараа Java хэлээр mini model checker хэрэгжүүлж, бүх боломжит богино үйл явдлын дараалалд системийн инвариантуудыг шалгана.

## 3. Системийн тодорхойлолт

### 3.1 Төлөвүүд

Бохь зарагч машин нь дараах гурван төлөвтэй.

| Төлөв | Тайлбар |
|---|---|
| `IDLE` | Машин зоос хүлээж байгаа төлөв |
| `READY` | Зоос орсон, бохь авах боломжтой төлөв |
| `SOLD_OUT` | Бохь дууссан төлөв |

### 3.2 Үйл явдлууд

| Event | Тайлбар |
|---|---|
| `insertCoin()` | Зоос хийх |
| `ejectCoin()` | Зоос буцааж авах |
| `turnCrank()` | Бохь авах хөшүүргийг эргүүлэх |
| `refill(n)` | Машинд n ширхэг бохь нэмэх |

### 3.3 Инвариантууд

Системийн төлөв ямар ч үйл явдлын дараа дараах гурван нөхцөлийг хангах ёстой.

| ID | Инвариант | Тайлбар |
|---|---|---|
| I1 | `gumballs >= 0` | Бохины үлдэгдэл сөрөг утгатай байж болохгүй |
| I2 | `(state == SOLD_OUT) == (gumballs == 0)` | Бохь дууссан төлөв болон үлдэгдэл 0 байх нөхцөл харилцан тэнцүү |
| I3 | `hasCoin == (state == READY)` | Зоос байгаа эсэх болон READY төлөв харилцан тэнцүү |

---

# Хэсэг A. FSM загварчлал

## A.1 Mermaid State Diagram

Бохь зарагч машины төлөвийн шилжилтийг Mermaid `stateDiagram-v2` ашиглан дүрслэв.

```mermaid
stateDiagram-v2
    [*] --> IDLE : new GumballMachine(n) [n > 0]
    [*] --> SOLD_OUT : new GumballMachine(n) [n == 0]

    IDLE --> READY : insertCoin / hasCoin=true
    IDLE --> IDLE : ejectCoin / false
    IDLE --> IDLE : turnCrank / false
    IDLE --> IDLE : refill(n) [n > 0] / gumballs += n

    READY --> READY : insertCoin / false, extra coin returned
    READY --> IDLE : ejectCoin / hasCoin=false
    READY --> IDLE : turnCrank [gumballs > 1] / dispense
    READY --> SOLD_OUT : turnCrank [gumballs == 1] / dispense
    READY --> READY : refill(n) [n > 0] / gumballs += n

    SOLD_OUT --> SOLD_OUT : insertCoin / false
    SOLD_OUT --> SOLD_OUT : ejectCoin / false
    SOLD_OUT --> SOLD_OUT : turnCrank / false
    SOLD_OUT --> IDLE : refill(n) [n > 0] / gumballs += n
```

**FSM-ийн шилжилтийн тоо:**

- IDLE: 4 шилжилт
- READY: 5 шилжилт
- SOLD_OUT: 4 шилжилт
- Эхлэлийн шилжилт: 2

Нийт 13 шилжилт, 2 эхлэлийн шилжилттэй.

`refill(n <= 0)` үйлдэл нь бүх төлөвт `false` буцааж, машинд ямар нэг өөрчлөлт оруулахгүй. Иймээс үүнийг үндсэн FSM-ийн шилжилтэд оруулахгүйгээр тусгай нөхцөл болгон тэмдэглэв.

---

# Хэсэг B. Шилжилтийн 100% хамралттай тестүүд

## B. Шилжилтийн хүснэгт
FSM загварт тодорхойлсон 13 шилжилт болон эхлэлийн 2 нөхцөлийг тус бүрд нь нэг 
тестээр шалгасан. Тест бүр тухайн төлөвт хүргэх богино бэлтгэл, event-ийн дуудалт болон үр дүнг баталгаажуулах assert агуулна.

| № | Эх төлөв | Event | Guard | Очих төлөв | Тестийн нэр |
|---|---|---|---|---|---|
| T01 | IDLE | insertCoin | - | READY | `insertCoinFromIdle` |
| T02 | IDLE | ejectCoin | - | IDLE | `ejectCoinFromIdle` |
| T03 | IDLE | turnCrank | - | IDLE | `turnCrankFromIdle` |
| T04 | IDLE | refill(n) | n > 0 | IDLE | `refillFromIdle` |
| T05 | READY | insertCoin | - | READY | `insertCoinFromReady` |
| T06 | READY | ejectCoin | - | IDLE | `ejectCoinFromReady` |
| T07 | READY | turnCrank | gumballs > 1 | IDLE | `turnCrankWithMultipleGumballs` |
| T08 | READY | turnCrank | gumballs == 1 | SOLD_OUT | `turnCrankWithLastGumball` |
| T09 | READY | refill(n) | n > 0 | READY | `refillFromReady` |
| T10 | SOLD_OUT | insertCoin | - | SOLD_OUT | `insertCoinFromSoldOut` |
| T11 | SOLD_OUT | ejectCoin | - | SOLD_OUT | `ejectCoinFromSoldOut` |
| T12 | SOLD_OUT | turnCrank | - | SOLD_OUT | `turnCrankFromSoldOut` |
| T13 | SOLD_OUT | refill(n) | n > 0 | IDLE | `refillFromSoldOut` |

### Эхлэлийн нөхцөл

| № | Үүсгэгч | Нөхцөл | Эхний төлөв |
|---|---|---|---|
| I-01 | `new GumballMachine(n)` | n > 0 | IDLE |
| I-02 | `new GumballMachine(n)` | n == 0 | SOLD_OUT |

### B.1 Шилжилтийн хамралт

Шилжилт бүрд тусдаа JUnit тест бичиж, тухайн шилжилтийн эхлэл болон төгсгөлийн төлөв, буцаах утга, бохины үлдэгдэл болон гаргасан бохины тоог шалгана.

**Хамралтын зорилт:** Transition Coverage = 100%.

### B.2 Тестийн ажиллуулалт

Тестүүдийг дараах командаар ажиллуулж, бүтэн гаралтыг `results/mvn-test-B.txt` файлд хадгалсан.

**Ажиллуулалтын үр дүн:**

| Үзүүлэлт | Үр дүн |
|---|---:|
| Нийт тест | 15 |
| Амжилттай | 14 |
| Алдаатай | 1 |
| Errors | 0 |
| Skipped | 0 |
| Build | FAILURE |

Алдаатай тест:

`readyTurnCrankWithLastGumballTransitionsToSoldOut`

Тестийн гаралтаас:

```text
Tests run: 15, Failures: 1, Errors: 0, Skipped: 0

GumballMachineTest.readyTurnCrankWithLastGumballTransitionsToSoldOut:
expected: <false> but was: <true>
```

### B.3 Илэрсэн алдааны тайлбар

`readyTurnCrankWithLastGumballTransitionsToSoldOut` тестэд машиныг нэг ширхэг бохьтойгоор үүсгэж, `insertCoin()` үйлдлээр `READY` төлөвт шилжүүлсний дараа `turnCrank()` үйлдлийг гүйцэтгэсэн. Үүний дараа машин `SOLD_OUT` төлөвт шилжиж, бохины үлдэгдэл `0`, гаргасан бохины тоо `1` болсон эсэхийг шалгасан.
    
Гэвч дараах assert амжилтгүй болсон:

```java
assertFalse(machine.hasCoin());
```

Тестийн үр дүнгээр `hasCoin` утга `false` байх ёстой боловч бодит утга `true` хэвээр байгааг илрүүлсэн. Энэ нь `SOLD_OUT` төлөвт `hasCoin == false` байх ёстой гэсэн I3 инвариантыг зөрчиж байна.

### B.Дүгнэлт

Шилжилтийн тестүүд нь FSM загварт тодорхойлсон 13 шилжилт болон эхлэлийн 2 нөхцөлийг тус тусад нь шалгаж, төлөвийн өөрчлөлт, event-ийн буцаах утга болон бохины үлдэгдлийг баталгаажууллаа. Гэвч шилжилтүүдийг тус бүрд нь шалгах нь системийн бүх боломжит event-ийн дараалалд инвариантууд хадгалагдана гэдгийг дангаараа батлахгүй. Энэ туршилтаар `SOLD_OUT` төлөвт шилжих үед `hasCoin` утга буруу хэвээр үлдэж байгааг илрүүлсэн бөгөөд уг алдааг дараагийн Хэсэг C-д bounded model checker ашиглан шалгана.

## Хэсэг C: Мини bounded model checker

### C.1. Checker-ийн хэрэгжүүлэлт

`ExplorerTest.java` файлд JUnit 5 ашиглан мини bounded model checker хэрэгжүүлсэн. Checker нь дараах дөрвөн event-ийг ашиглан машины төлөвийн өөрчлөлтийг шалгана.

- `insertCoin`
- `ejectCoin`
- `turnCrank`
- `refill(2)`

Эхний бохины тоог `0`, `1`, `3` гэсэн гурван утгаар сонгож, event-ийн дарааллын уртыг 0-ээс 5 хүртэл нэмэгдүүлэн шалгасан. Хайлт хийхдээ Iterative Deepening аргыг ашигласан бөгөөд гүн бүрд боломжит бүх event-ийн дарааллыг үүсгэж, дараалал бүрийг шинэ машины инстанц дээр ажиллуулсан.

Дараалал бүрийн event-ийг гүйцэтгэсний дараа дараах гурван инвариантыг шалгасан.

| Инвариант | Шалгах нөхцөл |
|---|---|
| I1 | `gumballs >= 0` |
| I2 | `(state == SOLD_OUT) == (gumballs == 0)` |
| I3 | `hasCoin == (state == READY)` |

Зөрчил илэрсэн тохиолдолд хайлтыг зогсоохгүйгээр бусад дарааллыг үргэлжлүүлэн шалгаж, хамгийн богино сөрөг жишээг хадгалж хэвлэдэг.

### C.2. Checker-ийн ажиллуулалтын үр дүн

Checker-ийг дараах командаар ажиллуулж, бүтэн гаралтыг `results/checker-bug.txt` файлд хадгалсан.

```bash
mvn test -Dtest=ExplorerTest 2>&1 | tee results/checker-bug.txt
```

**Ажиллуулалтын үр дүн:**

| Үзүүлэлт | Үр дүн |
|---|---:|
| Event-ийн тоо | 4 |
| Хамгийн их гүн | 5 |
| Эхний бохины тоо | 0, 1, 3 |
| Нийт шалгасан дараалал | 4095 |
| Инвариант зөрчсөн дараалал | 210 |
| Инвариант зөрчөөгүй дараалал | 3885 |
| JUnit тест | 1 |
| Build | FAILURE |

Нийт шалгах дарааллын тоо:

\[
(4^0+4^1+4^2+4^3+4^4+4^5)\times3
=1365\times3
=4095
\]

Checker-ийн бодит гаралт:

```text
Total sequences checked: 4095
Sequences with invariant violations: 210
Shortest counterexample: initialGumballs=1,
sequence=[insertCoin -> turnCrank],
invariant=I3: hasCoin == (state == READY)
```

### C.3. Хамгийн богино сөрөг жишээ (Counterexample)

Checker-ийн илрүүлсэн хамгийн богино сөрөг жишээ нь эхний бохины тоо `1` байх үеийн дараах хоёр үйлдэлтэй дараалал юм.

| Алхам | Үйлдэл | Төлөв | hasCoin | Бохины үлдэгдэл |
|---:|---|---|---|---:|
| Эхлэл | `new GumballMachine(1)` | IDLE | `false` | 1 |
| 1 | `insertCoin()` | READY | `true` | 1 |
| 2 | `turnCrank()` | SOLD_OUT | `true` | 0 |

Энэ дарааллын төгсгөлд машин `SOLD_OUT` төлөвт шилжиж, бохины үлдэгдэл `0` болсон боловч `hasCoin` утга `true` хэвээр үлдсэн. Иймээс `hasCoin == (state == READY)` гэсэн I3 инвариант зөрчигдсөн.

### Хэсэг B ба Хэсэг C-ийн харьцуулалт

Хэсэг B-д `readyTurnCrankWithLastGumballTransitionsToSoldOut` тестийн `assertFalse(machine.hasCoin())` шалгалт уг алдааг илрүүлсэн. Харин Хэсэг C-ийн checker нь зөвхөн урьдчилан тодорхойлсон нэг шилжилтийг бус, дөрвөн event-ийн 0–5 урттай бүх боломжит дарааллыг гурван өөр эхний бохины тоон дээр шалгаж, нийт 4095 дарааллын 210-д инвариантын зөрчил байгааг илрүүлсэн.

Iterative Deepening аргыг ашигласнаар урт дараалалд төөрөхгүйгээр хамгийн богино буюу `[insertCoin -> turnCrank]` гэсэн сөрөг жишээг олсон. Checker-ийн тест `210` зөрчилтэй дараалал илрүүлсэн тул `BUILD FAILURE` болсон нь хүлээгдэж буй үр дүн юм.

## Хэсэг D: Алдааг засах ба дахин баталгаажуулах

### D.1. Регресс тест нэмэх

Хэсэг C-д илрүүлсэн хамгийн богино сөрөг жишээ болох `[insertCoin -> turnCrank]` дарааллыг `GumballMachineTest.java` файлд `regressionLastGumballDispenseClearsCoinFlag` нэртэй регресс тест болгон нэмсэн.

Тестийн үед машиныг нэг ширхэг бохьтойгоор үүсгэж, эхлээд `insertCoin()` үйлдлийг, дараа нь `turnCrank()` үйлдлийг гүйцэтгэсэн. Үүний дараа машин `SOLD_OUT` төлөвт шилжсэн, `hasCoin` утга `false`, бохины үлдэгдэл `0`, гаргасан бохины тоо `1` болсон эсэхийг шалгасан.

Кодыг засахаас өмнө дараах командаар регресс тестийг ажиллуулсан.

```bash
mvn test -Dtest=GumballMachineTest 2>&1 | tee results/mvn-test-regression-red.txt
```

**Ажиллуулалтын үр дүн:**

| Үзүүлэлт | Үр дүн |
|---|---:|
| Нийт тест | 16 |
| Амжилттай | 14 |
| Алдаатай | 2 |
| Errors | 0 |
| Skipped | 0 |
| Build | FAILURE |

`regressionLastGumballDispenseClearsCoinFlag` болон `readyTurnCrankWithLastGumballTransitionsToSoldOut` тестүүд `assertFalse(machine.hasCoin())` шалгалт дээр амжилтгүй болсон. Бодит утга `true` байсан нь `SOLD_OUT` төлөвт шилжсэний дараа зоосны төлөв арилаагүй байгааг баталсан.

Регресс тест болон улаан үр дүнг D1 commit-д тусад нь хадгалсан.

### D.2. Алдааг засах

`GumballMachine.java` файлын `turnCrank()` методод сүүлийн бохь гаргах үед `state` утгыг `SOLD_OUT` болгож өөрчилж байсан боловч `hasCoin` талбарыг `false` болгох үйлдэл орхигдсон байсан.

Энэ алдааг засахын тулд сүүлийн бохь гаргах `else` хэсэгт дараах мөрийг нэмсэн.

```java
hasCoin = false;
state = State.SOLD_OUT;
```

Ингэснээр сүүлийн бохь гарсны дараа машин `SOLD_OUT` төлөвт шилжихийн зэрэгцээ зоос хадгалж байгаа төлөв арилдаг болсон. Үүний үр дүнд `hasCoin == (state == READY)` гэсэн I3 инвариант хадгалагдана.

### D.3. Bounded model checker-ээр дахин баталгаажуулах

Засвар хийсний дараа checker-ийг дараах командаар дахин ажиллуулсан.

```bash
mvn test -Dtest=ExplorerTest 2>&1 | tee results/checker-clean.txt
```

**Ажиллуулалтын үр дүн:**

| Үзүүлэлт | Үр дүн |
|---|---:|
| Нийт шалгасан дараалал | 4095 |
| Инвариант зөрчсөн дараалал | 0 |
| Хамгийн богино сөрөг жишээ | none |
| JUnit тест | 1 |
| Failures | 0 |
| Build | SUCCESS |

Checker нь 0-ээс 5 хүртэлх гүн дэх бүх боломжит event-ийн дарааллыг гурван өөр эхний бохины тоон дээр шалгаж, I1, I2, I3 инвариантуудын зөрчил илрүүлээгүй.

### D.4. Бүх тестийг дахин ажиллуулах

Засварын дараа бүх тестийг цэвэрлэж, дахин ажиллуулсан.

```bash
mvn clean test 2>&1 | tee results/mvn-test-final.txt
```

**Эцсийн үр дүн:**

| Тестийн класс | Нийт тест | Амжилттай | Алдаатай |
|---|---:|---:|---:|
| GumballMachineTest | 16 | 16 | 0 |
| ExplorerTest | 1 | 1 | 0 |
| **Нийт** | **17** | **17** | **0** |

- Errors: 0
- Skipped: 0
- Build: SUCCESS

Регресс тест засварын дараа амжилттай ажиллаж, өмнө илэрсэн алдаа дахин гарахгүй байгааг баталгаажуулсан.

### D.5. Дүгнэлт

Bounded model checker нь сонгосон гурван эхний бохины тоо, дөрвөн event болон 5 хүртэлх гүнтэй нийт 4095 дарааллыг шалгаж, инвариантын зөрчил илрүүлээгүй. Гэхдээ энэ нь систем бүрэн алдаагүй гэсэн баталгаа биш бөгөөд зөвхөн шалгасан оролт, event болон гүний хүрээнд зөрчилгүй байгааг харуулна. Үүнээс урт дараалал, өөр эхний утга болон шалгагчид оруулаагүй нөхцөлд алдаа байх боломжтой. Иймээс bounded model checking нь тодорхой хязгаарт системийн төлөвүүдийг системтэй шалгах арга боловч бүрэн формал баталгаажуулалтыг орлохгүй.

## AI ашиглалтын тэмдэглэл

Лабораторийн ажлыг гүйцэтгэх явцад AI хэрэгслийг даалгаврын шаардлагыг ойлгох, тестийн хувилбарууд болон bounded model checker-ийн хэрэгжүүлэлтийн бүтцийг боловсруулахад туслах зорилгоор ашигласан.

Тухайлбал:
- **A хэсэг:** FSM-ийн төлөв, үйл явдал болон шилжилтүүдийг тодорхойлох, төлөвийн диаграммын бүтцийг боловсруулахад санал авсан.
- **B хэсэг:** Төлөв болон шилжилт бүрийг шалгах JUnit тестийн хувилбаруудыг боловсруулахад тусламж авсан.
- **C хэсэг:** Event sequence үүсгэх, I1–I3 инвариантуудыг шалгах bounded model checker-ийн алгоритм, хэрэгжүүлэлтийн бүтцийг боловсруулахад ашигласан.
- **D хэсэг:** Илэрсэн counterexample-д үндэслэн regression test боловсруулах, алдааны шалтгаан болон засварын үр дүнг тайлбарлахад ашигласан.
- **README.md:** Лабораторийн ажлын бүтэц, туршилтын үр дүн, дүгнэлтийг цэгцтэй тайлбарлахад тусламж авсан.

AI-аас авсан санал, код болон тайлбаруудыг шууд эцсийн үр дүн гэж үзээгүй. Тэдгээрийг төслийн бодит код, даалгаврын шаардлагатай тулган шалгаж, Maven командаар тестүүдийг ажиллуулан үр дүнг баталгаажуулсан. Туршилтын тайланд зөвхөн бодитоор ажиллуулсан командын үр дүнг тусгасан.