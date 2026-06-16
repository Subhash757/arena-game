import { useMemo } from "react";
import * as THREE from "three";

interface Box {
  pos: [number, number, number];
  scale: [number, number, number];
  color: string;
  rotation: number;
}

export function Terrain() {
  const boxes = useMemo<Box[]>(() => {
    const result: Box[] = [];
    const rng = (seed: number) => {
      const x = Math.sin(seed) * 10000;
      return x - Math.floor(x);
    };

    const colors = ["#4a7c59", "#5a8c69", "#3d6b4a", "#6b8f5e", "#526b3d"];
    const structureColors = ["#8b7355", "#a0896b", "#756045", "#9c8060", "#6b5a3d"];

    for (let i = 0; i < 80; i++) {
      const angle = rng(i * 3.7) * Math.PI * 2;
      const dist = 10 + rng(i * 1.3) * 170;
      const x = Math.cos(angle) * dist;
      const z = Math.sin(angle) * dist;
      const height = 1 + rng(i * 5.1) * 4;
      const w = 2 + rng(i * 2.9) * 4;
      const d = 2 + rng(i * 7.1) * 4;

      result.push({
        pos: [x, height / 2, z],
        scale: [w, height, d],
        color: structureColors[Math.floor(rng(i * 11.3) * structureColors.length)],
        rotation: rng(i * 4.3) * Math.PI * 2,
      });
    }

    for (let i = 0; i < 200; i++) {
      const angle = rng(i * 6.1) * Math.PI * 2;
      const dist = 5 + rng(i * 2.7) * 180;
      const x = Math.cos(angle) * dist;
      const z = Math.sin(angle) * dist;
      const height = 0.5 + rng(i * 3.3) * 1.5;
      result.push({
        pos: [x, height / 2, z],
        scale: [1 + rng(i * 8.1) * 2, height, 1 + rng(i * 9.7) * 2],
        color: colors[Math.floor(rng(i * 4.9) * colors.length)],
        rotation: 0,
      });
    }

    return result;
  }, []);

  return (
    <group>
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, 0]} receiveShadow>
        <planeGeometry args={[600, 600, 40, 40]} />
        <meshLambertMaterial color="#3a5e3a" />
      </mesh>

      {boxes.map((box, i) => (
        <mesh
          key={i}
          position={box.pos}
          rotation={[0, box.rotation, 0]}
          castShadow
          receiveShadow
        >
          <boxGeometry args={box.scale} />
          <meshLambertMaterial color={box.color} />
        </mesh>
      ))}

      <mesh position={[0, -0.1, 0]} rotation={[-Math.PI / 2, 0, 0]}>
        <planeGeometry args={[600, 600]} />
        <meshLambertMaterial color="#2a4a2a" />
      </mesh>
    </group>
  );
}
