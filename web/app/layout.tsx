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
  title: "SpecDrift — Does your code match the plan?",
  description:
    "Check whether AI-built code still matches what you approved — even when every test passes.",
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
