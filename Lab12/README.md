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

stateDiagram-v2
    [*] --> IDLE : new Machine(n), n > 0,
    [*] --> SOLD_OUT : new Machine(0)

    IDLE --> READY : insertCoin / зоос хүлээн авна
    IDLE --> IDLE : ejectCoin / үл тоомсорлоно
    IDLE --> IDLE : turnCrank / үл тоомсорлоно
    IDLE --> IDLE : refill(n), n > 0 / нэмэгдүүлнэ

    READY --> READY : insertCoin / илүү зоос буцаана
    READY --> IDLE : ejectCoin / зоос буцаана
    READY --> IDLE : turnCrank [gumballs > 1] / бохь гаргана
    READY --> SOLD_OUT : turnCrank [gumballs == 1] / сүүлийн бохь гаргана
    READY --> READY : refill(n), n > 0 / нэмэгдүүлнэ

    SOLD_OUT --> SOLD_OUT : insertCoin / зоос буцаана
    SOLD_OUT --> SOLD_OUT : ejectCoin / үл тоомсорлоно
    SOLD_OUT --> SOLD_OUT : turnCrank / үл тоомсорлоно
    SOLD_OUT --> IDLE : refill(n), n > 0 / дахин дүүргэнэ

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

## 5. Шилжилтийн хүснэгт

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
