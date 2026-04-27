import { useRef, useState, useEffect } from "react";

/**
 * VideoPlayer — custom HTML5 video player without volume controls.
 *
 * Props:
 *   src — presigned URL string, or null to hide the player
 */
export default function VideoPlayer({ src }) {
  const videoRef = useRef(null);
  const [playing, setPlaying] = useState(false);
  const [currentTime, setCurrentTime] = useState(0);
  const [duration, setDuration] = useState(0);

  useEffect(() => {
    if (src && videoRef.current) {
      videoRef.current.play();
      setPlaying(true);
    }
  }, [src]);

  if (!src) return null;

  const toggle = () => {
    const v = videoRef.current;
    if (v.paused) { v.play(); setPlaying(true); }
    else { v.pause(); setPlaying(false); }
  };

  const seek = (e) => {
    const rect = e.currentTarget.getBoundingClientRect();
    const pct = (e.clientX - rect.left) / rect.width;
    videoRef.current.currentTime = pct * duration;
  };

  const fmt = (s) => {
    const m = Math.floor(s / 60);
    const sec = Math.floor(s % 60);
    return `${m}:${sec.toString().padStart(2, "0")}`;
  };

  const pct = duration ? (currentTime / duration) * 100 : 0;

  return (
    <div style={{ marginBottom: 20 }}>
      <video
        ref={videoRef}
        muted
        src={src}
        style={{ width: "100%", maxHeight: 500, display: "block" }}
        aria-label="Footage playback"
        onTimeUpdate={() => setCurrentTime(videoRef.current.currentTime)}
        onLoadedMetadata={() => setDuration(videoRef.current.duration)}
        onEnded={() => setPlaying(false)}
        onClick={toggle}
      />
      <div style={{
        display: "flex", alignItems: "center", gap: 10,
        padding: "8px 0", color: "#333", fontSize: 14,
      }}>
        <button onClick={toggle} style={{ cursor: "pointer", border: "none", background: "none", fontSize: 18 }}
          aria-label={playing ? "Pause" : "Play"}>
          {playing ? "⏸" : "▶"}
        </button>
        <span>{fmt(currentTime)}</span>
        <div
          onClick={seek}
          role="slider"
          tabIndex={0}
          aria-label="Seek"
          aria-valuenow={Math.round(pct)}
          style={{
            flex: 1, height: 6, background: "#ddd", borderRadius: 3,
            cursor: "pointer", position: "relative",
          }}
        >
          <div style={{
            width: `${pct}%`, height: "100%", background: "#333", borderRadius: 3,
          }} />
        </div>
        <span>{fmt(duration)}</span>
      </div>
    </div>
  );
}
