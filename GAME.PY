import { useRef } from "react";
import { useFrame } from "@react-three/fiber";
import * as THREE from "three";
import { useGameStore } from "../store/gameStore";

interface GameLoopProps {
  playerPosRef: React.MutableRefObject<THREE.Vector3>;
}

export function GameLoop({ playerPosRef }: GameLoopProps) {
  const updateBullets = useGameStore(s => s.updateBullets);
  const updateEnemies = useGameStore(s => s.updateEnemies);
  const updateZone = useGameStore(s => s.updateZone);
  const checkZoneDamage = useGameStore(s => s.checkZoneDamage);
  const phase = useGameStore(s => s.phase);

  useFrame((_, delta) => {
    if (phase !== "playing") return;
    const clampedDelta = Math.min(delta, 0.05);
    updateBullets(clampedDelta);
    updateEnemies(playerPosRef.current, clampedDelta);
    updateZone(clampedDelta);
    checkZoneDamage(playerPosRef.current, clampedDelta);
  });

  return null;
}
