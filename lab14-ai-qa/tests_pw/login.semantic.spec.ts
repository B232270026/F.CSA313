import { test, expect } from '@playwright/test';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

test('семантик локатороор нэвтрэх товч дарах', async ({ page }) => {
  const demo = process.env.DEMO || 'demo-v1.html';
  const fileUrl = pathToFileURL(resolve(demo)).href;

  await page.goto(fileUrl);

  const loginButton = page.getByRole('button', {
    name: 'Нэвтрэх'
  });

  await expect(loginButton).toHaveCount(1);
  await expect(loginButton).toBeVisible();
  await expect(loginButton).toBeEnabled();

  await loginButton.click();

  console.log(`Demo: ${demo}`);
  console.log('Semantic locator: getByRole(button, Нэвтрэх)');
  console.log('Login button clicked successfully');
});
