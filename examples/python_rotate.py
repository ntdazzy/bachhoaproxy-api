"""Ví dụ Python lấy và xoay IP tự động trên Bách Hóa Proxy (https://bachhoaproxy.com)."""
import json
import urllib.request

API_BASE = "https://api.bachhoaproxy.com"


def rotate_proxy(api_key: str, region: str = "") -> dict:
    """Gọi API tương thích KiotProxy trên BachHoaProxy để nhận IP dân cư mới."""
    qs = f"?key={api_key}" + (f"&region={region}" if region else "")
    req = urllib.request.Request(
        f"{API_BASE}/api/v1/kiot/new{qs}",
        headers={"Accept": "application/json", "User-Agent": "BachHoaProxy-Python-SDK/1.0"},
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


if __name__ == "__main__":
    print("Nhận mã API Key dùng thử 15 phút 0đ tại: https://bachhoaproxy.com/nhan-test")
