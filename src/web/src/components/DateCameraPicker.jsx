/**
 * DateCameraPicker — date input, camera dropdown, and "Load Footage" button.
 *
 * Props:
 *   cameras       — string[] of camera names
 *   camera        — currently selected camera
 *   date          — currently selected date (YYYY-MM-DD)
 *   onCameraChange(value) — called when camera selection changes
 *   onDateChange(value)   — called when date changes
 *   onLoad()              — called when "Load Footage" is clicked
 *   loading               — disables button while true
 */
export default function DateCameraPicker({
  cameras,
  camera,
  date,
  onCameraChange,
  onDateChange,
  onLoad,
  loading,
}) {
  return (
    <div style={{ display: "flex", gap: 12, marginBottom: 20, flexWrap: "wrap" }}>
      <input
        type="date"
        value={date}
        onChange={(e) => onDateChange(e.target.value)}
        aria-label="Select date"
      />
      <select
        value={camera}
        onChange={(e) => onCameraChange(e.target.value)}
        aria-label="Select camera"
      >
        <option value="">Select camera</option>
        {cameras.map((c) => (
          <option key={c} value={c}>
            {c}
          </option>
        ))}
      </select>
      <button
        onClick={onLoad}
        disabled={!camera || loading}
        aria-label="Load footage"
      >
        {loading ? "Loading…" : "Load Footage"}
      </button>
    </div>
  );
}
