// Ví dụ Node.js lấy và xoay IP tự động trên Bách Hóa Proxy (https://bachhoaproxy.com)
const API_BASE = "https://api.bachhoaproxy.com";

export async function getCurrentProxy(apiKey) {
  const res = await fetch(`${API_BASE}/api/v1/kiot/current?key=${encodeURIComponent(apiKey)}`);
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return res.json();
}

console.log("Tài liệu API đầy đủ: https://bachhoaproxy.com/docs");
