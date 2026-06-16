import { useRef, useMemo } from "react";
import { useFrame } from "@react-three/fiber";
import * as THREE from "three";
import { useGameStore } from "../store/gameStore";

function BulletMesh({ bullet }: { bullet: { id: string; position: THREE.Vector3; ownerId: string } }) {
  const meshRef = useRef<THREE.Mesh>(null);

  useFrame(() => {
    if (meshRef.current) {
      meshRef.current.position.copy(bullet.position);
    }
  });

  const isPlayerBullet = bullet.ownerId === "player";

  return (
    <mesh ref={meshRef} position={[bullet.position.x, bullet.position.y, bullet.position.z]}>
      <sphereGeometry args={[0.12, 6, 6]} />
      <meshBasicMaterial color={isPlayerBullet ? "#ffee00" : "#ff4400"} />
    </mesh>
  );
}

export function Bullets() {
  const bullets = useGameStore(s => s.bullets);

  return (
    <group>
      {bullets.map(b => (
        <BulletMesh key={b.id} bullet={b} />
      ))}
    </group>
  );
}
