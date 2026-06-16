import { useGameStore } from "../store/gameStore";
import { useEffect, useRef, useState } from "react";

export function HUD() {
  const {
    playerHealth, playerMaxHealth,
    playerArmor, playerMaxArmor,
    ammo, maxAmmo, reserveAmmo,
    kills, playersAlive, totalPlayers,
    zoneRadius, zoneTargetRadius,
    isReloading, reloadProgress,
    lastDamageTime,
  } = useGameStore();

  const [damageFlash, setDamageFlash] = useState(false);
  const prevDmg = useRef(0);

  useEffect(() => {
    if (lastDamageTime !== prevDmg.current) {
      prevDmg.current = lastDamageTime;
      setDamageFlash(true);
      const t = setTimeout(() => setDamageFlash(false), 300);
      return () => clearTimeout(t);
    }
  }, [lastDamageTime]);

  const hpPct = (playerHealth / playerMaxHealth) * 100;
  const armorPct = (playerArmor / playerMaxArmor) * 100;
  const zoneShrinking = zoneRadius > zoneTargetRadius;

  return (
    <div style={{ position: "fixed", inset: 0, pointerEvents: "none", fontFamily: "'Segoe UI', sans-serif", userSelect: "none" }}>
      {damageFlash && (
        <div style={{
          position: "absolute", inset: 0,
          background: "radial-gradient(ellipse at center, rgba(255,0,0,0.4) 0%, rgba(255,0,0,0.15) 60%, transparent 100%)",
          pointerEvents: "none",
        }} />
      )}

      <div style={{ position: "absolute", bottom: 32, left: 32, display: "flex", flexDirection: "column", gap: 8 }}>
        <div style={{ display: "flex", alignItems: "center", gap: 10 }}>
          <span style={{ fontSize: 13, color: "#aaa", width: 50, textAlign: "right" }}>HP</span>
          <div style={{ width: 200, height: 14, background: "rgba(0,0,0,0.5)", borderRadius: 7, border: "1px solid rgba(255,255,255,0.2)", overflow: "hidden" }}>
            <div style={{
              width: `${hpPct}%`,
              height: "100%",
              background: hpPct > 60 ? "#22ff66" : hpPct > 30 ? "#ffaa00" : "#ff2200",
              borderRadius: 7,
              transition: "width 0.15s, background 0.3s",
            }} />
          </div>
          <span style={{ fontSize: 14, color: "#fff", fontWeight: 700, minWidth: 36 }}>{Math.ceil(playerHealth)}</span>
        </div>

        <div style={{ display: "flex", alignItems: "center", gap: 10 }}>
          <span style={{ fontSize: 13, color: "#aaa", width: 50, textAlign: "right" }}>ARMOR</span>
          <div style={{ width: 200, height: 10, background: "rgba(0,0,0,0.5)", borderRadius: 5, border: "1px solid rgba(255,255,255,0.2)", overflow: "hidden" }}>
            <div style={{
              width: `${armorPct}%`,
              height: "100%",
              background: "#44aaff",
              borderRadius: 5,
              transition: "width 0.15s",
            }} />
          </div>
          <span style={{ fontSize: 13, color: "#aaa", minWidth: 36 }}>{Math.ceil(playerArmor)}</span>
        </div>
      </div>

      <div style={{ position: "absolute", bottom: 32, right: 32, textAlign: "right" }}>
        {isReloading ? (
          <div style={{ color: "#ffcc00", fontSize: 18, fontWeight: 700 }}>
            RELOADING... {Math.round(reloadProgress * 100)}%
          </div>
        ) : (
          <div style={{ display: "flex", alignItems: "baseline", gap: 6, justifyContent: "flex-end" }}>
            <span style={{ color: "#fff", fontSize: 40, fontWeight: 900, lineHeight: 1 }}>{ammo}</span>
            <span style={{ color: "#888", fontSize: 20 }}>/ {reserveAmmo}</span>
          </div>
        )}
        <div style={{ color: "#aaa", fontSize: 12, marginTop: 4 }}>
          {ammo === 0 && !isReloading ? (
            <span style={{ color: "#ff4400", fontWeight: 700 }}>EMPTY — press R</span>
          ) : "ASSAULT RIFLE"}
        </div>
      </div>

      <div style={{ position: "absolute", top: 16, right: 16, textAlign: "right" }}>
        <div style={{ background: "rgba(0,0,0,0.6)", borderRadius: 10, padding: "10px 16px", border: "1px solid rgba(255,255,255,0.1)" }}>
          <div style={{ color: "#fff", fontSize: 22, fontWeight: 900 }}>
            <span style={{ color: "#ffcc00" }}>#{playersAlive}</span>
            <span style={{ color: "#888", fontSize: 14, fontWeight: 400 }}> / {totalPlayers}</span>
          </div>
          <div style={{ color: "#aaa", fontSize: 11 }}>ALIVE</div>
          <div style={{ marginTop: 8, borderTop: "1px solid rgba(255,255,255,0.1)", paddingTop: 8 }}>
            <div style={{ color: "#fff", fontSize: 18, fontWeight: 700 }}>{kills} <span style={{ color: "#aaa", fontSize: 12, fontWeight: 400 }}>KILLS</span></div>
          </div>
        </div>
      </div>

      <div style={{ position: "absolute", top: 16, left: "50%", transform: "translateX(-50%)" }}>
        <div style={{
          background: "rgba(0,0,0,0.6)",
          borderRadius: 8,
          padding: "8px 20px",
          border: `1px solid ${zoneShrinking ? "#ff4400" : "#00aaff"}`,
          textAlign: "center",
        }}>
          <div style={{ color: zoneShrinking ? "#ff8800" : "#00aaff", fontSize: 12, fontWeight: 700 }}>
            {zoneShrinking ? "⚠ ZONE SHRINKING" : "SAFE ZONE"}
          </div>
          <div style={{ color: "#fff", fontSize: 13 }}>
            {Math.round(zoneRadius)}m → {Math.round(zoneTargetRadius)}m
          </div>
        </div>
      </div>

      <div style={{
        position: "absolute",
        top: "50%",
        left: "50%",
        transform: "translate(-50%, -50%)",
        pointerEvents: "none",
      }}>
        <div style={{
          width: 4, height: 4,
          background: "#fff",
          borderRadius: "50%",
          boxShadow: "0 0 6px rgba(255,255,255,0.8)",
        }} />
      </div>

      <div style={{ position: "absolute", bottom: 120, left: "50%", transform: "translateX(-50%)", textAlign: "center", opacity: 0.5 }}>
        <div style={{ color: "#fff", fontSize: 11 }}>WASD — Move &nbsp;|&nbsp; Click — Shoot &nbsp;|&nbsp; R — Reload &nbsp;|&nbsp; Mouse — Aim</div>
      </div>
    </div>
  );
}
