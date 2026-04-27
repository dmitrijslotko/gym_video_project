const API_BASE = import.meta.env.VITE_API_URL || "";

/**
 * Fetch the list of available camera names.
 * @returns {Promise<string[]>}
 */
export async function fetchCameras() {
  const res = await fetch(`${API_BASE}/api/cameras`);
  if (!res.ok) throw new Error(`Failed to fetch cameras: ${res.status}`);
  const data = await res.json();
  return data.cameras || [];
}

/**
 * Fetch footage files for a given camera and date.
 * @param {string} camera - Camera name
 * @param {string} date - Date string (YYYY-MM-DD)
 * @returns {Promise<Array<{key: string, name: string, url: string, size: number}>>}
 */
export async function fetchFootage(camera, date) {
  const params = new URLSearchParams({ camera, date });
  const res = await fetch(`${API_BASE}/api/footage?${params}`);
  if (!res.ok) throw new Error(`Failed to fetch footage: ${res.status}`);
  const data = await res.json();
  return data.files || [];
}

/**
 * Fetch available dates for a camera.
 * @param {string} camera - Camera name
 * @returns {Promise<string[]>}
 */
export async function fetchDates(camera) {
  const params = new URLSearchParams({ camera });
  const res = await fetch(`${API_BASE}/api/dates?${params}`);
  if (!res.ok) throw new Error(`Failed to fetch dates: ${res.status}`);
  const data = await res.json();
  return data.dates || [];
}
