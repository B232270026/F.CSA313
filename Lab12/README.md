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

## 2. Лабораторийн ажлын зорилго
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

## 4. Mermaid State Diagram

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

## 5. Шилжилтийн хүснэгт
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

### Шилжилтийн хамралт

Шилжилт бүрд тусдаа JUnit тест бичиж, тухайн шилжилтийн эхлэл болон төгсгөлийн төлөв, буцаах утга, бохины үлдэгдэл болон гаргасан бохины тоог шалгана.

**Хамралтын зорилт:** Transition Coverage = 100%.

### Тестийн ажиллуулалт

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

### Илэрсэн алдааны тайлбар

`readyTurnCrankWithLastGumballTransitionsToSoldOut` тестэд машиныг нэг ширхэг бохьтойгоор үүсгэж, `insertCoin()` үйлдлээр `READY` төлөвт шилжүүлсний дараа `turnCrank()` үйлдлийг гүйцэтгэсэн. Үүний дараа машин `SOLD_OUT` төлөвт шилжиж, бохины үлдэгдэл `0`, гаргасан бохины тоо `1` болсон эсэхийг шалгасан.
    
Гэвч дараах assert амжилтгүй болсон:

```java
assertFalse(machine.hasCoin());
```

Тестийн үр дүнгээр `hasCoin` утга `false` байх ёстой боловч бодит утга `true` хэвээр байгааг илрүүлсэн. Энэ нь `SOLD_OUT` төлөвт `hasCoin == false` байх ёстой гэсэн I3 инвариантыг зөрчиж байна.

### B.Дүгнэлт

Шилжилтийн тестүүд нь FSM загварт тодорхойлсон 13 шилжилт болон эхлэлийн 2 нөхцөлийг тус тусад нь шалгаж, төлөвийн өөрчлөлт, event-ийн буцаах утга болон бохины үлдэгдлийг баталгаажууллаа. Гэвч шилжилтүүдийг тус бүрд нь шалгах нь системийн бүх боломжит event-ийн дараалалд инвариантууд хадгалагдана гэдгийг дангаараа батлахгүй. Энэ туршилтаар `SOLD_OUT` төлөвт шилжих үед `hasCoin` утга буруу хэвээр үлдэж байгааг илрүүлсэн бөгөөд уг алдааг дараагийн Хэсэг C-д bounded model checker ашиглан шалгана.