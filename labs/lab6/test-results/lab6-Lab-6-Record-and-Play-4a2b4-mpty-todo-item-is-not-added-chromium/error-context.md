# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: lab6.spec.ts >> Lab 6: Record-and-Play base scenarios >> negative: empty todo item is not added
- Location: tests\lab6.spec.ts:14:7

# Error details

```
Test timeout of 30000ms exceeded.
```

```
Error: locator.fill: Test timeout of 30000ms exceeded.
Call log:
  - waiting for getByPlaceholder('What needs to be done?')

```

# Page snapshot

```yaml
- generic [ref=e2]:
  - heading "404" [level=1] [ref=e3]
  - paragraph [ref=e4]:
    - strong [ref=e5]: File not found
  - paragraph [ref=e6]: The site configured at this address does not contain the requested file.
  - paragraph [ref=e7]:
    - text: If this is your site, make sure that the filename case matches the URL as well as any file permissions.
    - text: For root URLs (like
    - code [ref=e8]: http://example.com/
    - text: ) you must provide an
    - code [ref=e9]: index.html
    - text: file.
  - paragraph [ref=e10]:
    - link "Read the full documentation" [ref=e11] [cursor=pointer]:
      - /url: https://help.github.com/pages/
    - text: for more information about using
    - strong [ref=e12]: GitHub Pages
    - text: .
  - generic [ref=e13]:
    - link "GitHub Status" [ref=e14] [cursor=pointer]:
      - /url: https://githubstatus.com
    - text: —
    - link "@githubstatus" [ref=e15] [cursor=pointer]:
      - /url: https://twitter.com/githubstatus
  - link [ref=e16] [cursor=pointer]:
    - /url: /
```

# Test source

```ts
  1  | import { expect, test } from "@playwright/test";
  2  | 
  3  | test.describe("Lab 6: Record-and-Play base scenarios", () => {
  4  |   test("positive: add new todo item", async ({ page }) => {
  5  |     await page.goto("/");
  6  | 
  7  |     const input = page.getByPlaceholder("What needs to be done?");
  8  |     await input.fill("Finish lab 6 report");
  9  |     await input.press("Enter");
  10 | 
  11 |     await expect(page.locator("ul.todo-list li label", { hasText: "Finish lab 6 report" })).toBeVisible();
  12 |   });
  13 | 
  14 |   test("negative: empty todo item is not added", async ({ page }) => {
  15 |     await page.goto("/");
  16 | 
  17 |     const input = page.getByPlaceholder("What needs to be done?");
> 18 |     await input.fill("   ");
     |                 ^ Error: locator.fill: Test timeout of 30000ms exceeded.
  19 |     await input.press("Enter");
  20 | 
  21 |     await expect(page.locator("ul.todo-list li")).toHaveCount(0);
  22 |   });
  23 | });
  24 | 
```