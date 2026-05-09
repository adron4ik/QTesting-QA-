import { expect, test } from "@playwright/test";

test.describe("Lab 6: Record-and-Play base scenarios", () => {
  test("positive: add new todo item", async ({ page }) => {
    await page.goto("/");

    const input = page.getByPlaceholder("What needs to be done?");
    await input.fill("Finish lab 6 report");
    await input.press("Enter");

    await expect(page.locator("ul.todo-list li label", { hasText: "Finish lab 6 report" })).toBeVisible();
  });

  test("negative: empty todo item is not added", async ({ page }) => {
    await page.goto("/");

    const input = page.getByPlaceholder("What needs to be done?");
    await input.fill("   ");
    await input.press("Enter");

    await expect(page.locator("ul.todo-list li")).toHaveCount(0);
  });
});
