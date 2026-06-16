import { useRef } from "react";
import { useFrame } from "@react-three/fiber";
import * as THREE from "three";
import { useGameStore } from "../store/gameStore";
import { Text } from "@react-three/drei";

function EnemyMesh({ enemy }: { enemy: { id: string; position: THREE.Vector3; health: number; maxHealth: number; isDead: boolean; state: string; rotation: number; color: string } }) {
  const meshRef = useRef<THREE.Group>(null);

  useFrame(() => {
    if (meshRef.current) {
      meshRef.current.position.copy(enemy.position);
      meshRef.current.rotation.y = enemy.rotation;
      meshRef.current.visible = !enemy.isDead;
    }
  });

  if (enemy.isDead) return null;

  const hp = enemy.health / enemy.maxHealth;

  return (
    <group ref={meshRef} position={[enemy.position.x, enemy.position.y, enemy.position.z]}>
      <mesh castShadow position={[0, 0, 0]}>
        <boxGeometry args={[1, 2, 1]} />
        <meshLambertMaterial color={enemy.color} />
      </mesh>

      <mesh castShadow position={[0, 1.4, 0]}>
        <boxGeometry args={[0.7, 0.7, 0.7]} />
        <meshLambertMaterial color={enemy.color} />
      </mesh>

      <mesh position={[0, 1, 0.55]}>
        <boxGeometry args={[0.2, 0.1, 0.05]} />
        <meshBasicMaterial color="#333" />
      </mesh>

      <group position={[0, 2.1, 0]}>
        <mesh position={[0, 0.05, 0]} rotation={[-Math.PI / 2, 0, 0]}>
          <planeGeometry args={[1.2, 0.12]} />
          <meshBasicMaterial color="#333" transparent opacity={0.7} />
        </mesh>
        <mesh position={[(hp - 1) * 0.6, 0.05, 0]} rotation={[-Math.PI / 2, 0, 0]}>
          <planeGeometry args={[hp * 1.2, 0.12]} />
          <meshBasicMaterial color={hp > 0.5 ? "#00ff44" : hp > 0.25 ? "#ffaa00" : "#ff2200"} />
        </mesh>
      </group>
    </group>
  );
}

export function Enemies() {
  const enemies = useGameStore(s => s.enemies);

  return (
    <group>
      {enemies.map(enemy => (
        <EnemyMesh key={enemy.id} enemy={enemy} />
      ))}
    </group>
  );
}
