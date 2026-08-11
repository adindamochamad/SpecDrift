import type { LaporanAnalisis } from "./types";
import { LAPORAN_DEMO_STATIS } from "./data-demo";

const URL_API_DEFAULT = "http://localhost:8000";
const BATAS_WAKTU_MS = 5000;

/** Base URL API — override via NEXT_PUBLIC_API_URL di production */
export function dapatkanUrlApi(): string {
  return process.env.NEXT_PUBLIC_API_URL ?? URL_API_DEFAULT;
}

/** Panggil POST /analyze — fallback ke data statis jika API tidak tersedia */
export async function jalankanAnalisis(
  sample = "naive-agent",
): Promise<LaporanAnalisis> {
  const urlApi = dapatkanUrlApi();
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), BATAS_WAKTU_MS);

  try {
    const respons = await fetch(`${urlApi}/analyze`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ sample }),
      signal: controller.signal,
    });

    if (!respons.ok) {
      throw new Error(`HTTP ${respons.status}`);
    }

    return (await respons.json()) as LaporanAnalisis;
  } catch {
    // Production tanpa API deploy tetap bisa demo dengan golden report
    await new Promise((resolve) => setTimeout(resolve, 650));
    return { ...LAPORAN_DEMO_STATIS };
  } finally {
    clearTimeout(timer);
  }
}
