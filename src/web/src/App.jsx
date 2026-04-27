import { useState, useEffect } from "react";
import { fetchCameras, fetchFootage } from "./api/footage.js";
import DateCameraPicker from "./components/DateCameraPicker.jsx";
import FootageList from "./components/FootageList.jsx";
import VideoPlayer from "./components/VideoPlayer.jsx";

export default function App() {
  const [cameras, setCameras] = useState([]);
  const [camera, setCamera] = useState("");
  const [date, setDate] = useState(new Date().toISOString().slice(0, 10));
  const [files, setFiles] = useState([]);
  const [playing, setPlaying] = useState(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    fetchCameras()
      .then(setCameras)
      .catch(() => setCameras([]));
  }, []);

  const loadFootage = async () => {
    if (!camera || !date) return;
    setLoading(true);
    try {
      setFiles(await fetchFootage(camera, date));
    } catch {
      setFiles([]);
    }
    setLoading(false);
  };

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

      <DateCameraPicker
        cameras={cameras}
        camera={camera}
        date={date}
        onCameraChange={setCamera}
        onDateChange={setDate}
        onLoad={loadFootage}
        loading={loading}
      />

      <VideoPlayer src={playing} />

      {files.length === 0 && !loading && (
        <p>No recordings found</p>
      )}

      <FootageList files={files} onSelect={setPlaying} />
    </div>
  );
}
