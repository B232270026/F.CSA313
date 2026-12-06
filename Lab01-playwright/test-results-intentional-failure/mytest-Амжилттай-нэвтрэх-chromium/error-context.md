# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: mytest.spec.ts >> Амжилттай нэвтрэх
- Location: tests/mytest.spec.ts:25:1

# Error details

```
Error: expect(locator).toBeVisible() failed

Locator: getByText('Wrong Products')
Expected: visible
Timeout: 5000ms
Error: element(s) not found

Call log:
  - Expect "toBeVisible" getByText('Wrong Products') with timeout 5000ms
  - waiting for getByText('Wrong Products')

```

```yaml
- banner:
  - button "Open Menu"
  - img "Open Menu"
  - text: Swag Labs
  - button "Cart, empty"
  - text: Products Name (A to Z)
  - combobox "Sort products":
    - option "Name (A to Z)" [selected]
    - option "Name (Z to A)"
    - option "Price (low to high)"
    - option "Price (high to low)"
- main:
  - button "View details for Sauce Labs Backpack":
    - img "Sauce Labs Backpack"
  - button "View details for Sauce Labs Backpack": Sauce Labs Backpack
  - text: carry.allTheThings() with the sleek, streamlined Sly Pack that melds uncompromising style with unequaled laptop and tablet protection. $29.99
  - button "Add to cart"
  - button "View details for Sauce Labs Bike Light":
    - img "Sauce Labs Bike Light"
  - button "View details for Sauce Labs Bike Light": Sauce Labs Bike Light
  - text: A red light isn't the desired state in testing but it sure helps when riding your bike at night. Water-resistant with 3 lighting modes, 1 AAA battery included. $9.99
  - button "Add to cart"
  - button "View details for Sauce Labs Bolt T-Shirt":
    - img "Sauce Labs Bolt T-Shirt"
  - button "View details for Sauce Labs Bolt T-Shirt": Sauce Labs Bolt T-Shirt
  - text: Get your testing superhero on with the Sauce Labs bolt T-shirt. From American Apparel, 100% ringspun combed cotton, heather gray with red bolt. $15.99
  - button "Add to cart"
  - button "View details for Sauce Labs Fleece Jacket":
    - img "Sauce Labs Fleece Jacket"
  - button "View details for Sauce Labs Fleece Jacket": Sauce Labs Fleece Jacket
  - text: It's not every day that you come across a midweight quarter-zip fleece jacket capable of handling everything from a relaxing day outdoors to a busy day at the office. $49.99
  - button "Add to cart"
  - button "View details for Sauce Labs Onesie":
    - img "Sauce Labs Onesie"
  - button "View details for Sauce Labs Onesie": Sauce Labs Onesie
  - text: Rib snap infant onesie for the junior automation engineer in development. Reinforced 3-snap bottom closure, two-needle hemmed sleeved and bottom won't unravel. $7.99
  - button "Add to cart"
  - button "View details for Test.allTheThings() T-Shirt (Red)":
    - img "Test.allTheThings() T-Shirt (Red)"
  - button "View details for Test.allTheThings() T-Shirt (Red)": Test.allTheThings() T-Shirt (Red)
  - text: This classic Sauce Labs t-shirt is perfect to wear when cozying up to your keyboard to automate a few tests. Super-soft and comfy ringspun combed cotton. $15.99
  - button "Add to cart"
- contentinfo:
  - list:
    - listitem:
      - link "X":
        - /url: https://x.com/saucelabs
    - listitem:
      - link "Facebook":
        - /url: https://www.facebook.com/saucelabs
    - listitem:
      - link "LinkedIn":
        - /url: https://www.linkedin.com/company/sauce-labs/
  - text: © 2026 Sauce Labs. All Rights Reserved. Terms of Service | Privacy Policy
```

# Test source

```ts
  1  | import { test, expect, type Page } from '@playwright/test';
  2  | 
  3  | // SauceDemo системд нэвтрэх функц
  4  | async function login(page: Page) {
  5  |   await page.goto('https://www.saucedemo.com/');
  6  | 
  7  |   // Хэрэглэгчийн нэр болон нууц үг оруулах
  8  |   await page.getByPlaceholder('Username').fill('standard_user');
  9  |   await page.getByPlaceholder('Password').fill('secret_sauce');
  10 | 
  11 |   // Нэвтрэх товч дарах
  12 |   await page.getByRole('button', { name: 'Login' }).click();
  13 | }
  14 | 
  15 | // Системээс гарах функц
  16 | async function logout(page: Page) {
  17 |   // Цэс нээх
  18 |   await page.getByRole('button', { name: 'Open Menu' }).click();
  19 | 
  20 |   // Logout хийх
  21 |   await page.locator('[data-test="logout-sidebar-link"]').click();
  22 | }
  23 | 
  24 | // Тест 1: Амжилттай нэвтрэх
  25 | test('Амжилттай нэвтрэх', async ({ page }) => {
  26 |   await login(page);
  27 | 
  28 |   // Бүтээгдэхүүний хуудас нээгдсэн эсэхийг шалгах
  29 |   await expect(page).toHaveURL(/inventory.html/);
> 30 |   await expect(page.getByText('Wrong Products')).toBeVisible();
     |                                                  ^ Error: expect(locator).toBeVisible() failed
  31 | 
  32 |   await logout(page);
  33 | 
  34 |   // Системээс гарсныг шалгах
  35 |   await expect(page).toHaveURL('https://www.saucedemo.com/');
  36 | });
  37 | 
  38 | // Тест 2: Амжилтгүй нэвтрэх
  39 | test('Буруу нууц үгээр нэвтрэх', async ({ page }) => {
  40 |   await page.goto('https://www.saucedemo.com/');
  41 | 
  42 |   // Зөв хэрэглэгчийн нэр, буруу нууц үг оруулах
  43 |   await page.getByPlaceholder('Username').fill('standard_user');
  44 |   await page.getByPlaceholder('Password').fill('wrong_sauce');
  45 | 
  46 |   await page.getByRole('button', { name: 'Login' }).click();
  47 | 
  48 |   // data-test атрибутаар алдааны мэдээлэл олох
  49 |   const errorMessage = page.locator('[data-test="error"]');
  50 | 
  51 |   // Алдааны мэдээлэл харагдаж буй эсэхийг шалгах
  52 |   await expect(errorMessage).toBeVisible();
  53 |   await expect(errorMessage).toContainText(
  54 |       'Username and password do not match any user in this service'
  55 |   );
  56 | 
  57 |   // Нэвтрэх хуудас дээр хэвээр байгааг шалгах
  58 |   await expect(page).toHaveURL('https://www.saucedemo.com/');
  59 | });
  60 | 
  61 | // Тест 3: Барааг сагсанд нэмэх (амжилттай нэвтэрч орсны дараа)
  62 | test('Барааг сагсанд нэмэх', async ({ page }) => {
  63 |   await login(page);
  64 | 
  65 |   // Бүтээгдэхүүний хуудас нээгдсэнийг шалгах
  66 |   await expect(page.getByText('Products')).toBeVisible();
  67 | 
  68 |   // Sauce Labs Backpack барааг сагсанд нэмэх
  69 |   await page.getByRole('button', { name: 'Add to cart' }).first().click();
  70 | 
  71 |   // Сагсны тоо 1 болсон эсэхийг шалгах
  72 |   await expect(page.locator('.shopping_cart_badge')).toHaveText('1');
  73 | 
  74 |   // Сагс руу орох
  75 |   await page.locator('.shopping_cart_link').click();
  76 | 
  77 |   // Сагсанд зөв бараа нэмэгдсэн эсэхийг шалгах
  78 |   await expect(page.getByText('Sauce Labs Backpack')).toBeVisible();
  79 | 
  80 |   // Системээс гарах
  81 |   await logout(page);
  82 | 
  83 |   // Нэвтрэх хуудас дээр очсон эсэхийг шалгах
  84 |   await expect(page).toHaveURL('https://www.saucedemo.com/');
  85 | });
```