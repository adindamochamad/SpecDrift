import type { ReactNode } from "react";

/** Highlight ringan untuk panel kode — tanpa dependency eksternal */

type BahasaKode = "markdown" | "python";

interface PropsKodeTerhighlight {
  konten: string;
  bahasa: BahasaKode;
}

function bungkusPola(teks: string, pola: RegExp, kelas: string): ReactNode {
  const bagian: ReactNode[] = [];
  let indeksTerakhir = 0;
  const regex = new RegExp(pola.source, "g");

  for (const kecocokan of teks.matchAll(regex)) {
    const indeks = kecocokan.index ?? 0;
    if (indeks > indeksTerakhir) {
      bagian.push(teks.slice(indeksTerakhir, indeks));
    }
    bagian.push(
      <span key={`${kelas}-${indeks}`} className={kelas}>
        {kecocokan[0]}
      </span>,
    );
    indeksTerakhir = indeks + kecocokan[0].length;
  }

  if (indeksTerakhir < teks.length) {
    bagian.push(teks.slice(indeksTerakhir));
  }

  return bagian.length > 0 ? bagian : teks;
}

function highlightMarkdown(baris: string): ReactNode {
  if (baris.startsWith("# ")) {
    return <span className="hl-judul">{baris}</span>;
  }
  if (baris.startsWith("## ")) {
    return (
      <>
        <span className="hl-heading">## </span>
        <span className="hl-req">{baris.slice(3)}</span>
      </>
    );
  }
  if (/\b(MUST|NOT acceptable|prohibited|SHALL)\b/i.test(baris)) {
    return bungkusPola(baris, /\b(MUST|NOT acceptable|prohibited|SHALL)\b/gi, "hl-keyword");
  }
  return baris;
}

function highlightPython(baris: string): ReactNode {
  const trimmed = baris.trimStart();

  if (trimmed.startsWith("#")) {
    return <span className="hl-komentar">{baris}</span>;
  }
  if (trimmed.startsWith("@")) {
    return <span className="hl-dekorator">{baris}</span>;
  }
  if (baris.includes("assert True")) {
    const [sebelum, sesudah] = baris.split("assert True");
    return (
      <>
        {sebelum}
        <span className="hl-keyword">assert</span>
        <span className="hl-theater"> True</span>
        {sesudah}
      </>
    );
  }

  let hasil: ReactNode = baris;
  if (/\b(def|return|assert)\b/.test(baris)) {
    hasil = bungkusPola(baris, /\b(def|return|assert)\b/g, "hl-keyword");
  }
  if (typeof hasil === "string" && /("|')/.test(hasil)) {
    hasil = bungkusPola(hasil, /(".*?"|'.*?')/g, "hl-string");
  }
  return hasil;
}

export function KodeTerhighlight({ konten, bahasa }: PropsKodeTerhighlight) {
  const baris = konten.split("\n");

  return (
    <pre className="panel-pre">
      <code className="panel-code">
        {baris.map((teksBaris, indeks) => (
          <span key={indeks} className="panel-baris">
            <span className="panel-nomor-baris" aria-hidden="true">
              {String(indeks + 1).padStart(2, " ")}
            </span>
            <span className="panel-isi-baris">
              {bahasa === "markdown"
                ? highlightMarkdown(teksBaris)
                : highlightPython(teksBaris)}
            </span>
          </span>
        ))}
      </code>
    </pre>
  );
}
