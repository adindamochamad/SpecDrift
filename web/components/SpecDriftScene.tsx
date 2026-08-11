"use client";

import { Float, Line } from "@react-three/drei";
import { Canvas, useFrame } from "@react-three/fiber";
import { useEffect, useMemo, useRef, useState } from "react";
import * as THREE from "three";

interface PosisiMouse {
  x: number;
  y: number;
}

/** Garis horizontal dokumen spec — terstruktur dan rapi */
function GarisDokumen({
  warna,
  posisiX,
  chaos = 0,
}: {
  warna: string;
  posisiX: number;
  chaos?: number;
}) {
  const baris = useMemo(() => {
    const hasil: [THREE.Vector3, THREE.Vector3][] = [];

    for (let indeks = 0; indeks < 9; indeks += 1) {
      const y = 1.3 - indeks * 0.28;
      const lebar = 1.5 - (indeks % 3) * 0.18;
      const geserY = chaos * Math.sin(indeks * 1.7) * 0.12;
      const geserX = chaos * Math.cos(indeks * 2.1) * 0.08;

      hasil.push([
        new THREE.Vector3(-lebar / 2 + geserX, y + geserY, chaos * 0.15),
        new THREE.Vector3(lebar / 2 + geserX, y + geserY - chaos * 0.05, chaos * 0.1),
      ]);
    }

    // Bingkai dokumen
    const sudut = [
      [-0.85, -0.55],
      [0.85, -0.55],
      [0.85, 1.45],
      [-0.85, 1.45],
      [-0.85, -0.55],
    ];
    for (let indeks = 0; indeks < sudut.length - 1; indeks += 1) {
      const [x1, y1] = sudut[indeks];
      const [x2, y2] = sudut[indeks + 1];
      hasil.push([
        new THREE.Vector3(x1, y1, 0),
        new THREE.Vector3(x2, y2, 0),
      ]);
    }

    return hasil;
  }, [chaos]);

  return (
    <group position={[posisiX, 0, 0]}>
      {baris.map((titik, indeks) => (
        <Line
          key={`${posisiX}-${indeks}`}
          points={titik}
          color={warna}
          lineWidth={1}
          transparent
          opacity={0.75 - chaos * 0.15}
        />
      ))}
    </group>
  );
}

/** Partikel penghubung yang putus di titik drift */
function PartikelDrift() {
  const meshRef = useRef<THREE.InstancedMesh>(null);
  const jumlah = 24;

  const posisiAwal = useMemo(() => {
    const arr = new Float32Array(jumlah * 3);
    for (let indeks = 0; indeks < jumlah; indeks += 1) {
      const t = indeks / jumlah;
      arr[indeks * 3] = -0.6 + t * 2.4;
      arr[indeks * 3 + 1] = Math.sin(t * Math.PI * 3) * 0.4;
      arr[indeks * 3 + 2] = Math.cos(t * Math.PI * 2) * 0.2;
    }
    return arr;
  }, []);

  useFrame((state) => {
    if (!meshRef.current) return;

    const waktu = state.clock.elapsedTime;
    const matriks = new THREE.Matrix4();
    const posisi = new THREE.Vector3();

    for (let indeks = 0; indeks < jumlah; indeks += 1) {
      const t = indeks / jumlah;
      const putus = t > 0.48;

      posisi.set(
        posisiAwal[indeks * 3] + Math.sin(waktu + indeks) * 0.03,
        posisiAwal[indeks * 3 + 1] + (putus ? Math.sin(waktu * 2 + indeks) * 0.15 : 0),
        posisiAwal[indeks * 3 + 2],
      );

      const skala = putus ? 0.6 + Math.sin(waktu * 3 + indeks) * 0.2 : 1;
      matriks.makeScale(skala, skala, skala);
      matriks.setPosition(posisi);
      meshRef.current.setMatrixAt(indeks, matriks);
    }

    meshRef.current.instanceMatrix.needsUpdate = true;
  });

  return (
    <instancedMesh ref={meshRef} args={[undefined, undefined, jumlah]}>
      <sphereGeometry args={[0.025, 8, 8]} />
      <meshBasicMaterial color="#7C5CFC" transparent opacity={0.7} />
    </instancedMesh>
  );
}

/** Garis divergensi dari spec ke drift — warna ungu ke merah */
function GarisDivergensi() {
  const titik = useMemo(
    () =>
      [
        new THREE.Vector3(-0.2, 0.4, 0),
        new THREE.Vector3(0.3, 0.1, 0.1),
        new THREE.Vector3(1.2, -0.3, 0.2),
        new THREE.Vector3(2.0, -0.8, 0.35),
      ] as [THREE.Vector3, THREE.Vector3, THREE.Vector3, THREE.Vector3],
    [],
  );

  return (
    <Line
      points={titik}
      color="#FF3B30"
      lineWidth={2}
      transparent
      opacity={0.85}
      dashed
      dashSize={0.12}
      gapSize={0.06}
    />
  );
}

function AdeganUtama({ mouse }: { mouse: PosisiMouse }) {
  const grupRef = useRef<THREE.Group>(null);

  useFrame((state) => {
    if (!grupRef.current) return;

    grupRef.current.rotation.y =
      mouse.x * 0.22 + Math.sin(state.clock.elapsedTime * 0.35) * 0.06;
    grupRef.current.rotation.x = mouse.y * 0.12;
  });

  return (
    <group ref={grupRef}>
      <GarisDokumen warna="#7C5CFC" posisiX={-1.6} chaos={0} />
      <GarisDokumen warna="#FF3B30" posisiX={1.6} chaos={1} />
      <GarisDivergensi />
      <PartikelDrift />
    </group>
  );
}

export function SpecDriftScene() {
  const [mouse, setMouse] = useState<PosisiMouse>({ x: 0, y: 0 });
  const [siapRender, setSiapRender] = useState(false);

  useEffect(() => {
    const mediaQuery = window.matchMedia("(prefers-reduced-motion: reduce)");
    const layarKecil = window.matchMedia("(max-width: 768px)");

    const perbarui = () => {
      setSiapRender(!mediaQuery.matches && !layarKecil.matches);
    };

    perbarui();
    mediaQuery.addEventListener("change", perbarui);
    layarKecil.addEventListener("change", perbarui);

    const handlerMouse = (event: MouseEvent) => {
      setMouse({
        x: (event.clientX / window.innerWidth) * 2 - 1,
        y: -(event.clientY / window.innerHeight) * 2 + 1,
      });
    };

    window.addEventListener("mousemove", handlerMouse);

    return () => {
      mediaQuery.removeEventListener("change", perbarui);
      layarKecil.removeEventListener("change", perbarui);
      window.removeEventListener("mousemove", handlerMouse);
    };
  }, []);

  if (!siapRender) return null;

  return (
    <div className="hero-scene" aria-hidden="true">
      <Canvas
        camera={{ position: [0, 0, 6], fov: 42 }}
        dpr={[1, 1.5]}
        gl={{ alpha: true, antialias: true }}
        style={{ background: "transparent" }}
      >
        <ambientLight intensity={0.35} />
        <pointLight position={[4, 4, 4]} intensity={0.7} color="#7C5CFC" />
        <pointLight position={[-3, -2, 3]} intensity={0.45} color="#FF3B30" />
        <Float speed={1.2} rotationIntensity={0.15} floatIntensity={0.25}>
          <AdeganUtama mouse={mouse} />
        </Float>
      </Canvas>
    </div>
  );
}
