import { useRef, useEffect, useCallback } from "react";
import { useFrame, useThree } from "@react-three/fiber";
import { useKeyboardControls } from "@react-three/drei";
import * as THREE from "three";
import { useGameStore } from "../store/gameStore";

enum Controls {
  forward = "forward",
  back = "back",
  left = "left",
  right = "right",
  jump = "jump",
  reload = "reload",
}

const MOVE_SPEED = 8;
const JUMP_FORCE = 12;
const GRAVITY = -25;

interface PlayerProps {
  onPositionUpdate: (pos: THREE.Vector3) => void;
}

export function Player({ onPositionUpdate }: PlayerProps) {
  const playerRef = useRef<THREE.Group>(null);
  const velocity = useRef(new THREE.Vector3());
  const isOnGround = useRef(true);
  const yaw = useRef(0);
  const pitch = useRef(0);
  const { camera, gl } = useThree();
  const [, getControls] = useKeyboardControls<Controls>();

  const { shoot, startReload, finishReload, setReloadProgress, isReloading, ammo, reserveAmmo, phase } = useGameStore();
  const reloadTimer = useRef(0);

  useEffect(() => {
    const handleMouseMove = (e: MouseEvent) => {
      if (document.pointerLockElement !== gl.domElement) return;
      yaw.current -= e.movementX * 0.002;
      pitch.current -= e.movementY * 0.002;
      pitch.current = Math.max(-0.8, Math.min(0.8, pitch.current));
    };

    const handleClick = (e: MouseEvent) => {
      if (document.pointerLockElement !== gl.domElement) {
        gl.domElement.requestPointerLock();
        return;
      }
      if (phase !== "playing") return;

      if (ammo <= 0) {
        if (reserveAmmo > 0) startReload();
        return;
      }

      const dir = new THREE.Vector3(0, 0, -1);
      dir.applyEuler(new THREE.Euler(pitch.current, yaw.current, 0, "YXZ"));
      dir.normalize();

      const pos = playerRef.current?.position.clone() ?? new THREE.Vector3();
      pos.y += 1.5;

      shoot(pos, dir);
    };

    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.code === "KeyR" && phase === "playing") {
        startReload();
      }
    };

    document.addEventListener("mousemove", handleMouseMove);
    document.addEventListener("click", handleClick);
    document.addEventListener("keydown", handleKeyDown);

    return () => {
      document.removeEventListener("mousemove", handleMouseMove);
      document.removeEventListener("click", handleClick);
      document.removeEventListener("keydown", handleKeyDown);
    };
  }, [gl, shoot, startReload, isReloading, ammo, reserveAmmo, phase]);

  useFrame((_, delta) => {
    if (!playerRef.current || phase !== "playing") return;

    const controls = getControls();

    if (isReloading) {
      reloadTimer.current += delta;
      const reloadDuration = 2.0;
      const progress = Math.min(1, reloadTimer.current / reloadDuration);
      setReloadProgress(progress);
      if (reloadTimer.current >= reloadDuration) {
        finishReload();
        reloadTimer.current = 0;
      }
    } else {
      reloadTimer.current = 0;
    }

    const forward = new THREE.Vector3(
      -Math.sin(yaw.current),
      0,
      -Math.cos(yaw.current)
    );
    const right = new THREE.Vector3(
      Math.cos(yaw.current),
      0,
      -Math.sin(yaw.current)
    );

    const moveDir = new THREE.Vector3();
    if (controls.forward) moveDir.add(forward);
    if (controls.back) moveDir.sub(forward);
    if (controls.right) moveDir.add(right);
    if (controls.left) moveDir.sub(right);

    if (moveDir.length() > 0) moveDir.normalize();

    velocity.current.x = moveDir.x * MOVE_SPEED;
    velocity.current.z = moveDir.z * MOVE_SPEED;

    if (controls.jump && isOnGround.current) {
      velocity.current.y = JUMP_FORCE;
      isOnGround.current = false;
    }

    velocity.current.y += GRAVITY * delta;

    const pos = playerRef.current.position;
    pos.x += velocity.current.x * delta;
    pos.y += velocity.current.y * delta;
    pos.z += velocity.current.z * delta;

    pos.x = Math.max(-195, Math.min(195, pos.x));
    pos.z = Math.max(-195, Math.min(195, pos.z));

    if (pos.y <= 1) {
      pos.y = 1;
      velocity.current.y = 0;
      isOnGround.current = true;
    }

    playerRef.current.rotation.y = yaw.current;

    const camOffset = new THREE.Vector3(0, 4, 8);
    camOffset.applyEuler(new THREE.Euler(0, yaw.current, 0));
    const camPos = pos.clone().add(camOffset);
    camPos.y += pitch.current * 3;

    camera.position.lerp(camPos, 0.15);
    const lookTarget = pos.clone().add(new THREE.Vector3(0, 1.5, 0));
    camera.lookAt(lookTarget);

    onPositionUpdate(pos.clone());
    (useGameStore.getState() as any).setPlayerPos?.(pos.clone());
  });

  return (
    <group ref={playerRef} position={[0, 1, 0]}>
      <mesh castShadow position={[0, 0, 0]}>
        <boxGeometry args={[1, 2, 1]} />
        <meshLambertMaterial color="#3498db" />
      </mesh>

      <mesh castShadow position={[0, 1.4, 0]}>
        <boxGeometry args={[0.7, 0.7, 0.7]} />
        <meshLambertMaterial color="#2980b9" />
      </mesh>

      <mesh castShadow position={[0, 1, 0.6]}>
        <boxGeometry args={[0.25, 0.12, 0.6]} />
        <meshLambertMaterial color="#555" />
      </mesh>

      <mesh position={[-0.55, 0.2, 0]} rotation={[0, 0, Math.PI / 2]}>
        <boxGeometry args={[0.8, 0.25, 0.25]} />
        <meshLambertMaterial color="#2980b9" />
      </mesh>
      <mesh position={[0.55, 0.2, 0]} rotation={[0, 0, Math.PI / 2]}>
        <boxGeometry args={[0.8, 0.25, 0.25]} />
        <meshLambertMaterial color="#2980b9" />
      </mesh>
    </group>
  );
}
