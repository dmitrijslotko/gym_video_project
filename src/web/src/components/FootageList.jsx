/**
 * FootageList — clickable list of video files showing name and size.
 *
 * Props:
 *   files    — Array<{ key: string, name: string, url: string, size: number }>
 *   onSelect(url) — called when a file is clicked
 */
export default function FootageList({ files, onSelect }) {
  if (files.length === 0) return null;

  return (
    <ul style={{ listStyle: "none", padding: 0 }} aria-label="Footage file list">
      {files.map((f) => (
        <li
          key={f.key}
          style={{
            padding: "8px 0",
            borderBottom: "1px solid #eee",
            cursor: "pointer",
          }}
          role="button"
          tabIndex={0}
          aria-label={`Play ${f.name}`}
          onClick={() => onSelect(f.url)}
          onKeyDown={(e) => e.key === "Enter" && onSelect(f.url)}
        >
          <strong>{f.name}</strong>
          <span style={{ marginLeft: 12, color: "#888" }}>
            {(f.size / 1024 / 1024).toFixed(1)} MB
          </span>
        </li>
      ))}
    </ul>
  );
}
