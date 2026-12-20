const { test, expect } = require("@playwright/test");

test("one click increments by one", async ({ page }) => {
  await page.goto("/");
  await page.click("#inc");
  await expect(page.locator("#count")).toHaveText("1");
});
