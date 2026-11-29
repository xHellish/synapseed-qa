// ===
// Imports
// ---
import { expect, test } from "@playwright/test";

// ===
// Constantes
// ---
const API_PREFIX = "/api/v1";
const PHONE_DIGITS = "88880000";

// ===
// Pruebas
// ---
// La persona crea una cuenta sintetica y guarda una zona por la interfaz
test("CP-RF03-09 crear zona propia desde la interfaz", async ({ page, request }) => {
  const suffix = String(Math.floor(Math.random() * 100000000)).padStart(8, "0");
  const identification = "2" + suffix;
  const password = "QaB-" + identification;
  const name = "Zona E2E " + identification;
  const registration = await request.post(API_PREFIX + "/auth/register", {
    data: {
      identification: identification,
      full_name: "Persona E2E B " + identification,
      email: "qa.b.e2e." + identification + "@example.com",
      phone: PHONE_DIGITS,
      password: password,
    },
  });
  expect(registration.status()).toBe(201);

  await page.goto("/login");
  await page.getByLabel("Número de identificación:").fill(identification);
  await page.getByLabel("Contraseña:", { exact: true }).fill(password);
  const loginResponsePromise = page.waitForResponse(function (response) {
    return response.url().endsWith(API_PREFIX + "/auth/login");
  });
  await page.getByRole("button", { name: "Iniciar sesión" }).click();
  const loginResponse = await loginResponsePromise;
  expect(loginResponse.status()).toBe(200);
  await expect(page).toHaveURL(/\/zones$/);

  await page.goto("/zones/new");
  await page.getByLabel("Nombre").fill(name);
  await page.getByLabel("Ubicación").fill("Cartago, Costa Rica");

  const selections = [
    { index: 0, label: "20°C - 25°C" },
    { index: 1, label: "Media" },
    { index: 2, label: "Franco" },
    { index: 3, label: "Buena" },
  ];
  for (const selection of selections) {
    await page.getByRole("combobox").nth(selection.index).click();
    await page.getByRole("option", { name: selection.label, exact: true }).click();
  }

  const createResponsePromise = page.waitForResponse(function (response) {
    return response.url().endsWith(API_PREFIX + "/zones");
  });
  await page.getByRole("button", { name: "Guardar zona" }).click();
  const createResponse = await createResponsePromise;
  expect(createResponse.status()).toBe(201);
  await expect(page).toHaveURL(/\/zones$/);
  await expect(page.getByRole("cell", { name: name, exact: true })).toBeVisible();
});
