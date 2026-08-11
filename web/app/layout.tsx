import type { Metadata } from "next";
import { Instrument_Serif } from "next/font/google";
import { GeistMono } from "geist/font/mono";
import { GeistSans } from "geist/font/sans";

import { PenyediaLenis } from "@/components/PenyediaLenis";
import "./globals.css";

const instrumentSerif = Instrument_Serif({
  variable: "--font-instrument-serif",
  subsets: ["latin"],
  weight: "400",
  style: ["normal", "italic"],
});

export const metadata: Metadata = {
  title: "SpecDrift — Spec fidelity guard for agentic development",
  description:
    "Catch when your agent ships code that passes every test but doesn't match the spec you approved.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body
        className={`${instrumentSerif.variable} ${GeistSans.variable} ${GeistMono.variable} antialiased`}
      >
        <PenyediaLenis>{children}</PenyediaLenis>
      </body>
    </html>
  );
}
