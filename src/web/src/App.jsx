import { useState, useEffect } from "react";
import { fetchCameras, fetchFootage } from "./api/footage.js";
import FootageList from "./components/FootageList.jsx";
import VideoPlayer from "./components/VideoPlayer.jsx";

export default function App() {
  const [camera, setCamera] = useState("");
  const [date, setDate] = useState(new Date().toISOString().slice(0, 10));
  const [files, setFiles] = useState([]);
  const [playing, setPlaying] = useState(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    fetchCameras()
      .then((cams) => { if (cams.length > 0) setCamera(cams[0]); })
      .catch(() => {});
  }, []);

  useEffect(() => {
    if (!camera || !date) return;
    setLoading(true);
    fetchFootage(camera, date)
      .then(setFiles)
      .catch(() => setFiles([]))
      .finally(() => setLoading(false));
  }, [camera, date]);

  return (
    <div style={{ maxWidth: 900, margin: "0 auto", padding: 20 }}>
      <div style={{ display: "flex", alignItems: "center", gap: 16, marginBottom: 20 }}>
        <a href="https://bjjacademy.lv" target="_blank" rel="noopener noreferrer">
          <img
            src="https://bjjacademy.lv/images/logos-footer.svg"
            alt="BJJ Academy Latvia"
            style={{ height: 50, filter: "brightness(0)" }}
          />
        </a>
        <h1 style={{ margin: 0 }}>Footage Viewer</h1>
      </div>

      <div style={{ marginBottom: 20 }}>
        <input
          type="date"
          value={date}
          onChange={(e) => setDate(e.target.value)}
          aria-label="Select date"
        />
        {loading && <span style={{ marginLeft: 12 }}>Loading...</span>}
      </div>

      <VideoPlayer src={playing} />

      {files.length === 0 && !loading && <p>No recordings found</p>}

      <FootageList files={files} onSelect={setPlaying} />
    </div>
  );
}
