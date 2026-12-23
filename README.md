# Bách Hóa Proxy (BachHoaProxy) — Official REST API & SDK

[![Website](https://img.shields.io/badge/Website-bachhoaproxy.com-FF6041?style=flat-square)](https://bachhoaproxy.com)
[![Test 15p 0đ](https://img.shields.io/badge/Free_Trial-15_Ph%C3%BAt_0%C4%91-10B981?style=flat-square)](https://bachhoaproxy.com/nhan-test)
[![Facebook Fanpage](https://img.shields.io/badge/Facebook-fb.com%2Fbachhoaproxy-1877F2?style=flat-square)](https://www.facebook.com/bachhoaproxy/)
[![API Docs](https://img.shields.io/badge/Docs-bachhoaproxy.com%2Fdocs-006BFF?style=flat-square)](https://bachhoaproxy.com/docs)

Tài liệu tích hợp API chính thức và code mẫu (Python / Node.js) của **Bách Hóa Proxy** (**BachHoaProxy** — [https://bachhoaproxy.com](https://bachhoaproxy.com)): nền tảng cung cấp **Proxy Xoay Dân Cư Việt Nam (VNPT / Viettel / FPT)**, **Proxy 4G/5G SIM vật lý**, **Proxy IPv4/IPv6 Tĩnh Private 1:1 (Việt Nam · Mỹ US · Singapore SG · Nhật Bản JP)** và **21 công cụ MMO miễn phí 0đ**.

---

## Kênh chính thức của Bách Hóa Proxy (BachHoaProxy)

- **Trang chủ & Bảng giá trực tiếp:** [https://bachhoaproxy.com](https://bachhoaproxy.com)
- **Nhận cổng Proxy Test 15 phút 0đ (không cần đăng ký):** [https://bachhoaproxy.com/nhan-test](https://bachhoaproxy.com/nhan-test)
- **Tài liệu REST API & Tương thích KiotProxy / TMProxy:** [https://bachhoaproxy.com/docs](https://bachhoaproxy.com/docs)
- **21 Công cụ MMO miễn phí 0đ (Check IP, Check Proxy 200 dòng, 2FA Live, WebRTC):** [https://bachhoaproxy.com/tools](https://bachhoaproxy.com/tools)
- **Fanpage Facebook chính thức:** [https://www.facebook.com/bachhoaproxy/](https://www.facebook.com/bachhoaproxy/)
- **Zalo hỗ trợ trực tiếp 24/7:** [https://zalo.me/0836503378](https://zalo.me/0836503378) (`0836 503 378`)
- **Telegram Shop Bot tự động 24/7:** [https://t.me/bhproxy_bot](https://t.me/bhproxy_bot)

---

## Các dòng Proxy đang cung cấp trên BachHoaProxy

1. **[Proxy Xoay Dân Cư Việt Nam](https://bachhoaproxy.com/proxy-xoay-viet-nam):** IP cáp quang thật VNPT, Viettel, FPT; đổi IP tự động hoặc qua API chuẩn KiotProxy / TMProxy; hỗ trợ thuê lẻ từ `2.500đ/giờ`.
2. **[Proxy Tĩnh ISP Private 1:1 (VN · US · SG · JP)](https://bachhoaproxy.com/proxy-tinh-isp):** 1 người 1 IPv4 cố định riêng suốt chu kỳ tại Việt Nam, Mỹ (`US`), Singapore (`SG`) và Nhật Bản (`JP`) cho nuôi Via, BM Ads, TikTok Shop, Etsy, PayPal.
3. **[Proxy IPv6 Dân Cư VNPT Private 1:1](https://bachhoaproxy.com/proxy-ipv6-viet-nam):** Dải `/64` riêng biệt chỉ từ `1.000đ/giờ` (`20.000đ/30 ngày`).
4. **[Proxy Mobile 4G/5G SIM Thật](https://bachhoaproxy.com/proxy-4g-viet-nam):** Cấp từ dàn Box Phone 4G vật lý, hỗ trợ HTTP, SOCKS5 & UDP.
5. **[Proxy Dân Cư Quốc Tế 190+ Nước (Tính theo GB)](https://bachhoaproxy.com/proxy-quoc-te):** Lưu lượng GB không giới hạn ngày hết hạn, chọn quốc gia & giữ phiên Sticky.
6. **[Proxy Gaming SOCKS5 Mở UDP 2 Chiều](https://bachhoaproxy.com/proxy-gaming-socks5-udp):** Dành riêng cho giả lập Android (LDPlayer, MuMu) và treo game online ping thấp.

---

## Tích hợp nhanh API Đổi IP (Tương thích sẵn GPM-Login, AdsPower, GenLogin, MaxCare)

Mỗi Proxy Key trên **BachHoaProxy** đều hỗ trợ đồng thời chuẩn REST API gốc và chuẩn tương thích 1:1 với **KiotProxy / TMProxy** để anh em gắn thẳng vào phần mềm đang dùng mà không phải viết lại tool:

### 1. Lấy cổng Proxy hiện tại
```bash
curl -fsS "https://api.bachhoaproxy.com/api/v1/kiot/current?key=YOUR_PROXY_API_KEY"
```

### 2. Gọi xoay IP mới theo vùng miền / nhà mạng
```bash
curl -fsS "https://api.bachhoaproxy.com/api/v1/kiot/new?key=YOUR_PROXY_API_KEY&region=bac"
```

Xem thêm ví dụ đầy đủ bằng Python và Node.js trong thư mục [`examples/`](./examples/) hoặc truy cập trực tiếp [https://bachhoaproxy.com/docs](https://bachhoaproxy.com/docs).
