import Link from "next/link";

import { AlurKiro } from "@/components/AlurKiro";
import { BagianHero } from "@/components/BagianHero";
import { CaraKerja } from "@/components/CaraKerja";
import { DampakPerbandingan } from "@/components/DampakPerbandingan";
import { DemoBersebelahan } from "@/components/DemoBersebelahan";
import { FooterSitus } from "@/components/FooterSitus";
import { KomponenMuncul } from "@/components/KomponenMuncul";
import { NavigasiMobile } from "@/components/NavigasiMobile";
import { PenunjukSilang } from "@/components/PenunjukSilang";
import { PitaKepercayaan } from "@/components/PitaKepercayaan";
import { PitaMasalah } from "@/components/PitaMasalah";

export default function Home() {
  return (
    <>
      <div className="noise-overlay" aria-hidden="true" />

      <header className="site-header site-header--sticky">
        <Link href="/" className="logo">
          Spec<span>Drift</span>
        </Link>
        <nav className="nav-links">
          <a href="#how-it-works" className="nav-link-desktop">
            How it works
          </a>
          <a href="#kiro" className="nav-link-desktop">
            Kiro
          </a>
          <a
            href="https://github.com/adindamochamad/SpecDrift"
            target="_blank"
            rel="noopener noreferrer"
          >
            GitHub
          </a>
          <a href="#demo" className="nav-cta">
            Demo
          </a>
        </nav>
        <NavigasiMobile />
      </header>

      <PenunjukSilang idTarget="demo" />

      <main>
        <BagianHero />
        <PitaKepercayaan />
        <PitaMasalah />

        <KomponenMuncul>
          <DemoBersebelahan />
        </KomponenMuncul>

        <KomponenMuncul penundaanMs={80}>
          <CaraKerja />
        </KomponenMuncul>

        <KomponenMuncul penundaanMs={120}>
          <AlurKiro />
        </KomponenMuncul>

        <KomponenMuncul penundaanMs={160}>
          <DampakPerbandingan />
        </KomponenMuncul>
      </main>

      <FooterSitus />
    </>
  );
}
