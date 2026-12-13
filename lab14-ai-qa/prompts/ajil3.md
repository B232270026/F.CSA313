# Ажил 3 — Self-healing ба семантик локатор

## 1. AI-ийн мэдээлэл

| Үзүүлэлт | Мэдээлэл |
|---|---|
| AI хэрэгсэл | ChatGPT |
| AI загвар | GPT-6 |
| Огноо | 2026-12-20 |
| Зорилго | Эвдэрсэн локаторыг AI ашиглан сэргээх |

## 2. Prompt

Та программ хангамжийн чанарын баталгаа болон Playwright автомат тестийн инженер.

Миний анхны demo-v1.html хуудасны тест #loginBtn CSS локатор ашиглан Нэвтрэх товчийг дардаг.

Харин demo-v2.html хуудасны DOM өөрчлөгдсөнөөс тест TimeoutError алдаатай болсон.

Даалгавар:

1. Доорх demo-v2.html файлын DOM бүтцийг шинжил.
2. Эвдэрсэн #loginBtn локаторын оронд шинэ локатор санал болго.
3. Яагаад тухайн локаторыг сонгосноо тайлбарла.
4. Локаторын итгэлцлийн түвшин болон үндэслэлийг тайлбарла.
5. Playwright TypeScript тестийн код гарга.
6. DOM-д байхгүй элемент, ID болон attribute зохиож болохгүй.
7. HTML файлыг өөрчлөхгүй.
8. Анхны тестийг өөрчлөхгүй, тусдаа self-healing тест боловсруул.

Доорх нь demo-v2.html файлын DOM хавсаргасан.

**Хавсаргасан файл:** `demo-v2.html`

## 3. AI-ийн бүтэн хариулт

### Self-healing тест ба семантик локаторын шинжилгээ

#### 3.1. demo-v2.html файлын DOM шинжилгээ

Таны оруулсан `demo-v2.html` файлын DOM бүтцийг шинжлэхэд нэвтрэх хэсэг дараах бүтэцтэй байна.

```html
<form class="auth-form">
  <div class="field">
    <input name="user_email" type="email" placeholder="И-мэйл хаяг">
  </div>
  <div class="field">
    <input name="user_password" type="password" placeholder="Нууц үг">
  </div>
  <button class="btn btn-primary" type="submit">Нэвтрэх</button>
</form>
```

DOM-д дараах элементүүд байна.

`demo-v2.html`

| Элемент | Attribute | Утга |
|---|---|---|
| Form | class | auth-form |
| Email input | name | user_email |
| Email input | type | email |
| Password input | name | user_password |
| Password input | type | password |
| Button | class | btn btn-primary |
| Button | type | submit |
| Button | text | Нэвтрэх |

Анхны тестийн локатор:

```typescript
page.locator('#loginBtn')
```

Шинэ DOM бүтцэд `id="loginBtn"` байхгүй болсон тул Playwright тухайн элементийг олж чадахгүй, хүлээлгийн хугацаа дуусахад `TimeoutError` алдаа үүснэ.

#### 3.2. Шинэ локаторын санал

Хамгийн тохиромжтой семантик локатор:

```typescript
page.getByRole('button', { name: 'Нэвтрэх', exact: true })
```

Энэ локатор нь товчны ID болон CSS class-аас хамаарахгүйгээр тухайн элементийн үүрэг (role) болон хүртээмжийн нэр (accessible name)-ээр хайна.

**Өмнөх локатор**

**#loginBtn**

Элемент олдохгүй — TimeoutError

**Self-healing локатор**

**getByRole('button', name: 'Нэвтрэх')**

DOM-д тохирох элемент байна.

Нэвтрэх

button — type="submit"

#### 3.3. Локатор сонгосон үндэслэл

- HTML-д `button` элемент бодитоор байгаа.
- Товчны нэр нь `Нэвтрэх` байна.
- ID болон CSS class өөрчлөгдсөн ч ажиллах боломжтой.
- `exact: true` ашигласнаар нэр нь яг тохирох товчийг сонгоно.
- Playwright-ийн семантик локатор ашиглах зарчимд нийцнэ.
- DOM-д байхгүй ID, attribute болон элемент ашиглаагүй.

#### 3.4. Локаторын итгэлцлийн түвшин

Санал болгосон локаторын итгэлцэл:

**99% — Маш өндөр**

DOM шинжилгээнд үндэслэсэн AI-ийн ойролцоо үнэлгээ бөгөөд хэмжилтээр баталгаажуулсан магадлал биш.

| Локатор | Итгэлцэл | Үндэслэл |
|---|---:|---|
| `#loginBtn` | 0% | Шинэ DOM-д байхгүй |
| `getByRole('button', ...)` | 99% | Үүрэг болон нэр тохирч байгаа |
| `getByText('Нэвтрэх', { exact: true })` | 95% | Текст тохирч байгаа |
| `button[type="submit"]` | 90% | Attribute тохирч байгаа |
| `.btn.btn-primary` | 85% | CSS class тохирч байгаа боловч дизайн өөрчлөгдөх эрсдэлтэй |

Дээрх хувиуд нь локаторуудын найдвартай байдлын харьцангуй үнэлгээ юм. `getByRole()` нь тухайн DOM-д хамгийн тохиромжтой сонголт гэж үзсэн.

#### 3.5. Playwright TypeScript self-healing тестийн код

`tests_pw` хавтас дотор `login.self-healing.spec.ts` нэртэй шинэ файл үүсгэнэ.

```typescript
import { test, expect } from '@playwright/test';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

test('Self-healing login button test', async ({ page }) => {
  const demo = process.env.DEMO || 'demo-v2.html';
  const fileUrl = pathToFileURL(resolve(demo)).href;

  await page.goto(fileUrl);

  // Анхны эвдэрсэн локатор
  const originalLocator = page.locator('#loginBtn');

  // Шинэ семантик локатор
  const healedLocator = page.getByRole('button', {
    name: 'Нэвтрэх',
    exact: true
  });

  let loginButton = originalLocator;

  // Self-healing механизм
  if (await originalLocator.count() === 0) {
    console.log('Original locator failed: #loginBtn');
    console.log('Self-healing locator applied');
    console.log('New locator: getByRole(button, Нэвтрэх)');
    console.log('Confidence: 99% (estimated)');

    loginButton = healedLocator;
  }

  // Локаторын давхардлыг шалгах
  await expect(loginButton).toHaveCount(1);

  // Товч харагдаж байгаа эсэх
  await expect(loginButton).toBeVisible();

  // Товч идэвхтэй эсэх
  await expect(loginButton).toBeEnabled();

  // Нэвтрэх товчийг дарах
  await loginButton.click();

  console.log('Login button clicked successfully');
});
```

#### 3.6. Self-healing механизмын ажиллах зарчим

#### 3.7. Тест ажиллуулах команд

Git Bash терминал дээр:

```bash
DEMO=demo-v2.html npx playwright test tests_pw/login.self-healing.spec.ts 2>&1 | tee results/pw-v2-healed.txt
```

PowerShell ашиглаж байгаа бол:

```powershell
$env:DEMO="demo-v2.html"
npx playwright test tests_pw/login.self-healing.spec.ts 2>&1 | Tee-Object -FilePath results/pw-v2-healed.txt
```

Хүлээгдэж буй үр дүн:

```text
Running 1 test using 1 worker

Original locator failed: #loginBtn
Self-healing locator applied
New locator: getByRole(button, Нэвтрэх)
Confidence: 99% (estimated)
Login button clicked successfully

1 passed
```

#### 3.8. Шаардлагын биелэлт

| Шаардлага | Төлөв |
|---|---|
| DOM бүтцийг шинжлэх | Биелсэн |
| Шинэ локатор санал болгох | Биелсэн |
| Сонголтын үндэслэл тайлбарлах | Биелсэн |
| Итгэлцлийн түвшин тодорхойлох | Биелсэн |
| TypeScript тест боловсруулах | Биелсэн |
| Байхгүй элемент зохиохгүй байх | Биелсэн |
| HTML файлыг өөрчлөхгүй байх | Биелсэн |
| Анхны тестийг өөрчлөхгүй байх | Биелсэн |
| Тусдаа self-healing тест | Боловсруулсан |
| Тест ажиллуулж баталгаажуулах | Хүлээгдэж буй |

#### 3.9. Дүгнэлт

DOM бүтэц өөрчлөгдсөнөөс `#loginBtn` локатор ажиллахгүй болсон. Уг асуудлыг AI-д суурилсан DOM шинжилгээгээр илрүүлж, `getByRole('button', { name: 'Нэвтрэх', exact: true })` семантик локаторыг санал болгосон. Self-healing механизм нь анхны локатор олдохгүй үед шинэ локатор ашиглан тестийг үргэлжлүүлэх боломжтой.

**Тайлбар:** HTML болон анхны тестийг өөрчлөөгүй. Шинэ тест нь AI-ийн санал болгосон урьдчилан тодорхойлсон fallback локатор ашигладаг бөгөөд ажиллах бүрдээ AI-аар локатор үүсгэдэг механизм биш. HTML файлыг төслийн үндсэн хавтаст байрладаг гэж тооцсон. Тестийг бодитоор ажиллуулаагүй тул `1 passed` нь хүлээгдэж буй үр дүн юм. Мөн өгөгдсөн HTML-д нэвтрэлтийн баталгаажуулалтын логик байхгүй учраас зөвхөн товчийг олж, дарах үйлдлийг тестэлсэн.

---

## 4. Нэмэлт тайлбар

Энэ хэсэг нь AI-ийн анхны хариултаас тусдаа нэмэлт тайлбар болно.

### 4.1. Self-healing механизмын дараалал

1. `DEMO` хувьсагчаар HTML файлыг сонгоно.
2. `pathToFileURL()` ашиглан файлын URL үүсгэнэ.
3. Playwright ашиглан хуудсыг нээнэ.
4. Анхны `#loginBtn` локаторыг шалгана.
5. Анхны локатор олдохгүй бол AI-ийн санал болгосон семантик локаторыг ашиглана.
6. Сонгосон элемент нэг ширхэг байгаа эсэхийг шалгана.
7. Элемент харагдаж, идэвхтэй байгаа эсэхийг шалгана.
8. Нэвтрэх товчийг дарна.
9. Туршилтын үр дүнг терминал болон лог файлд хадгална.

### 4.2. Туршилтын нотолгооны файлууд

| Файл | Зориулалт |
|---|---|
| `results/pw-v1.txt` | Анхны локаторын туршилт |
| `results/pw-v2-broken.txt` | Эвдэрсэн локаторын туршилт |
| `results/pw-v2-healed.txt` | Self-healing туршилт |
| `results/pw-semantic-v1.txt` | Demo-v1 семантик локаторын туршилт |
| `results/pw-semantic-v2.txt` | Demo-v2 семантик локаторын туршилт |

### 4.3. AI-ийн хариултыг хадгалсан тухай

AI-ийн хариултын үндсэн агуулга, код, хүснэгт, тайлбар болон итгэлцлийн үнэлгээг товчлоогүй. Зөвхөн Markdown гарчгийн шатлал, кодын блокийн хэл, хүснэгтийн формат болон илүүдэл тэмдэглэгээг зассан.

AI-ийн анхны хариултад self-healing механизмын ажиллах зарчим гэсэн гарчиг байсан боловч агуулга байгаагүй тул нэмэлт тайлбар хэсэгт механизмыг тусад нь тайлбарласан.

AI-ийн санал болгос     он 99%-ийн итгэлцэл нь бодит хэмжилтийн үр дүн биш. Туршилтын бодит үр дүнг `results/` хавтас дахь лог файлуудаар баталгаажуулна.