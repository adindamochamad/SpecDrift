/** Tipe response API SpecDrift — selaras dengan api/app/schemas.py */

export interface DriftItem {
  requirement_id: string;
  severity: string;
  spec_mengatakan: string;
  kode_menunjukkan: string;
  confidence: number;
  berkas_terkait: string[];
}

export interface LaporanAnalisis {
  fidelity_score: number;
  requirements_checked: number;
  requirements_matched: number;
  metode: string;
  drifts: DriftItem[];
  duration_ms: number;
}

export type StatusAnalisis = "idle" | "memuat" | "selesai" | "gagal";
