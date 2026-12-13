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
