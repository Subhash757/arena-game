import { useRef } from "react";
import { useFrame } from "@react-three/fiber";
import * as THREE from "three";
import { useGameStore } from "../store/gameStore";

export function SafeZone() {
  const zoneRef = useRef<THREE.Mesh>(null);
  const { zoneRadius, zoneCenter } = useGameStore();

  useFrame(() => {
    if (zoneRef.current) {
      zoneRef.current.scale.set(zoneRadius, 1, zoneRadius);
      zoneRef.current.position.set(zoneCenter.x, 0.05, zoneCenter.y);
    }
  });

  return (
    <group>
      <mesh ref={zoneRef} rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.05, 0]}>
        <circleGeometry args={[1, 64]} />
        <meshBasicMaterial color="#00aaff" transparent opacity={0.08} side={THREE.DoubleSide} />
      </mesh>

      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[zoneCenter.x, 0.06, zoneCenter.y]}>
        <ringGeometry args={[zoneRadius - 0.5, zoneRadius + 0.5, 64]} />
        <meshBasicMaterial color="#00ccff" transparent opacity={0.7} side={THREE.DoubleSide} />
      </mesh>
    </group>
  );
}

export function ZoneWall() {
  const wallRef = useRef<THREE.Mesh>(null);
  const { zoneRadius, zoneCenter } = useGameStore();

  useFrame(() => {
    if (wallRef.current) {
      wallRef.current.scale.set(zoneRadius * 2, 1, zoneRadius * 2);
      wallRef.current.position.set(zoneCenter.x, 25, zoneCenter.y);
    }
  });

  return (
    <mesh ref={wallRef} position={[0, 25, 0]}>
      <cylinderGeometry args={[1, 1, 50, 64, 1, true]} />
      <meshBasicMaterial color="#0066ff" transparent opacity={0.15} side={THREE.DoubleSide} />
    </mesh>
  );
}
