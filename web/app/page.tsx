import Link from "next/link";

import { AlurKiro } from "@/components/AlurKiro";
import { BagianHero } from "@/components/BagianHero";
import { DampakPerbandingan } from "@/components/DampakPerbandingan";
import { DemoBersebelahan } from "@/components/DemoBersebelahan";
import { FooterSitus } from "@/components/FooterSitus";
import { KomponenMuncul } from "@/components/KomponenMuncul";
import { NavigasiMobile } from "@/components/NavigasiMobile";
import { PenjelasanSingkat } from "@/components/PenjelasanSingkat";
import { PenunjukSilang } from "@/components/PenunjukSilang";
import { PitaKonteks } from "@/components/PitaKonteks";

export default function Home() {
  return (
    <>
      <div className="noise-overlay" aria-hidden="true" />

      <header className="site-header site-header--sticky">
        <Link href="/" className="logo">
          Spec<span>Drift</span>
        </Link>
        <nav className="nav-links">
          <a href="#demo" className="nav-link-desktop">
            Demo
          </a>
          <a href="#how-it-works" className="nav-link-desktop">
            How it works
          </a>
          <a
            href="https://github.com/adindamochamad/SpecDrift"
            target="_blank"
            rel="noopener noreferrer"
          >
            GitHub
          </a>
          <a href="#demo" className="nav-cta">
            Run comparison
          </a>
        </nav>
        <NavigasiMobile />
      </header>

      <PenunjukSilang idTarget="demo" />

      <main>
        <BagianHero ringkas />

        <PitaKonteks />

        <DemoBersebelahan utama />

        <KomponenMuncul penundaanMs={60}>
          <PenjelasanSingkat />
        </KomponenMuncul>

        <KomponenMuncul penundaanMs={100}>
          <DampakPerbandingan />
        </KomponenMuncul>

        <KomponenMuncul penundaanMs={140}>
          <AlurKiro />
        </KomponenMuncul>
      </main>

      <FooterSitus />
    </>
  );
}
