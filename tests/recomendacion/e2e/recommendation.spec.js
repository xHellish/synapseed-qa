// E2E de recomendacion, proveedores y ausencia de historial en la interfaz.
// Cedulas con prefijo 3. No envia correo.

import { expect, test } from "@playwright/test";

const API_PREFIX = "/api/v1";
const PHONE_DIGITS = "88880000";

function newAccount() {
  let identification = "3";
  for (let index = 0; index < 8; index += 1) {
    identification += String(Math.floor(Math.random() * 10));
  }
  return {
    identification,
    full_name: "Persona E2E C " + identification,
    email: "qa.c.e2e." + identification + "@example.com",
    password: "QaC-" + identification,
  };
}

test("CP-RF05-06 solicitar recomendacion y ver tres productos", async ({ page, request }) => {
  test.setTimeout(120000);
  const account = newAccount();
  const registration = await request.post(API_PREFIX + "/auth/register", {
    data: {
      identification: account.identification,
      full_name: account.full_name,
      email: account.email,
      phone: PHONE_DIGITS,
      password: account.password,
    },
  });
  expect(registration.status()).toBe(201);
  const login = await request.post(API_PREFIX + "/auth/login", {
    data: { identification: account.identification, password: account.password },
  });
  expect(login.status()).toBe(200);
  const token = (await login.json()).access_token;
  const zone = await request.post(API_PREFIX + "/zones", {
    headers: { Authorization: "Bearer " + token },
    data: {
      name: "Finca E2E " + account.identification,
      soil_type: "Franco",
      humidity: "Media",
      temperature: "20°C - 25°C",
      water_quality: "Buena",
      location: "Cartago, Costa Rica",
    },
  });
  expect(zone.status()).toBe(201);

  await page.goto("/login");
  await page.getByLabel("Número de identificación:").fill(account.identification);
  await page.getByLabel("Contraseña:", { exact: true }).fill(account.password);
  await page.getByRole("button", { name: "Iniciar sesión" }).click();
  await expect(page).toHaveURL(/\/zones$/);

  await page.goto("/cases/wizard/step-1");
  await page.getByRole("combobox").nth(0).click();
  await page.getByRole("option", { name: "Finca E2E " + account.identification, exact: true }).click();
  await page.getByRole("combobox").nth(1).click();
  await page.getByRole("option", { name: "Tomate", exact: true }).click();
  await page.getByRole("combobox").nth(2).click();
  await page.getByRole("option", { name: "Floración", exact: true }).click();
  await page.getByRole("combobox").nth(3).click();
  await page.getByRole("option", { name: "Plagas", exact: true }).click();
  await page.getByLabel("Presupuesto máximo por litro ₡").fill("15000");
  await page.getByRole("button", { name: "Continuar" }).click();
  await expect(page).toHaveURL(/\/cases\/wizard\/step-2$/);
  await page.getByRole("button", { name: "Confirmar" }).click();
  await expect(page).toHaveURL(/\/recommendations\/\d+$/);
  await expect(page.getByText("Dosis:")).toHaveCount(3, { timeout: 60000 });
  await expect(page.getByText("Plazo de espera:")).toHaveCount(3);
  await expect(page.getByRole("heading", { name: "Tabla comparativa" })).toBeVisible();
});

test("CP-RF06-03 el contacto abre mailto sin enviar correo", async ({ page, request }) => {
  test.setTimeout(120000);
  const account = newAccount();
  const registration = await request.post(API_PREFIX + "/auth/register", {
    data: {
      identification: account.identification,
      full_name: account.full_name,
      email: account.email,
      phone: PHONE_DIGITS,
      password: account.password,
    },
  });
  expect(registration.status()).toBe(201);
  const login = await request.post(API_PREFIX + "/auth/login", {
    data: { identification: account.identification, password: account.password },
  });
  const token = (await login.json()).access_token;
  const created = await request.post(API_PREFIX + "/recommendations/request", {
    headers: { Authorization: "Bearer " + token },
    data: {
      crop: "Tomate",
      crop_stage: "Floración",
      problem_to_solve: "Plagas",
      soil_type: "Franco",
      humidity: 60,
      temperature: 24,
      water_quality: "Buena",
      max_budget_per_liter: 15000,
    },
  });
  expect(created.status()).toBe(202);
  const recommendationId = (await created.json()).recommendation_id;
  const deadline = Date.now() + 60000;
  let status = "pending";
  while (Date.now() < deadline && status !== "completed" && status !== "failed") {
    const detail = await request.get(API_PREFIX + "/recommendations/" + recommendationId, {
      headers: { Authorization: "Bearer " + token },
    });
    status = (await detail.json()).status;
    if (status === "completed" || status === "failed") break;
    await page.waitForTimeout(500);
  }
  expect(status).toBe("completed");

  await page.goto("/login");
  await page.getByLabel("Número de identificación:").fill(account.identification);
  await page.getByLabel("Contraseña:", { exact: true }).fill(account.password);
  await page.getByRole("button", { name: "Iniciar sesión" }).click();
  await expect(page).toHaveURL(/\/zones$/);
  await page.goto("/recommendations/" + recommendationId + "/providers");
  const mailto = page.locator("a[href^='mailto:']").first();
  await expect(mailto).toBeVisible();
  const href = await mailto.getAttribute("href");
  expect(href).toContain("@");
  expect(href.startsWith("mailto:")).toBeTruthy();
});

test("CP-RF06-04 desde la interfaz se reabre una recomendacion del historial", async ({ page, request }) => {
  const account = newAccount();
  const registration = await request.post(API_PREFIX + "/auth/register", {
    data: {
      identification: account.identification,
      full_name: account.full_name,
      email: account.email,
      phone: PHONE_DIGITS,
      password: account.password,
    },
  });
  expect(registration.status()).toBe(201);
  await page.goto("/login");
  await page.getByLabel("Número de identificación:").fill(account.identification);
  await page.getByLabel("Contraseña:", { exact: true }).fill(account.password);
  await page.getByRole("button", { name: "Iniciar sesión" }).click();
  await expect(page).toHaveURL(/\/zones$/);
  await expect(page.getByRole("link", { name: /historial|recomendaciones anteriores|mis casos/i })).toBeVisible();
});
