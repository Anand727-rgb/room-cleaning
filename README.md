# Hostel Room Cleaning — 24/7 Portal

A dedicated, mobile-first **Hostel Room Cleaning** web application (PWA) built exclusively for managing room cleaning turns across ~12 roommates.

## Features Implemented
- **Room Cleaning Only:** Focused strictly on hostel room cleaning — no unrelated tasks.
- **24/7 Continuous Backend + Scheduler:** Runs continuously with a background 24/7 scheduler thread checking cleaning turns every 30 seconds (`Asia/Kolkata` timezone by default).
- **Admin Login & Shareable Invite Link:** Admin logs in, updates room/admin details, and gets a one-tap copyable & WhatsApp-shareable invite link (`/join/<token>`).
- **Roommate Mobile + OTP Verification:** Roommates open the invite link, enter their Full Name & 10-digit Mobile Number, and verify with a 6-digit OTP.
  - Runs out-of-the-box in **`demo` SMS mode** (displays the 6-digit OTP on screen for instant testing without API keys).
  - Supports real SMS OTP & reminders via **Fast2SMS** or **Twilio** by setting `.env`.
- **Alphabetical & Twice-Weekly Weekday Schedule:** Once members join, Admin selects **2 weekdays (Mon–Fri)** (weekends Saturday & Sunday are strictly blocked) and generates the alphabetical (`A → Z`) cleaning schedule.
- **6:00 PM Alert → 10-Minute Reminders → 9:00 PM Deadline:**
  - Sends mobile notification (Web Push + in-app alert chime + optional SMS) at **6:00 PM**.
  - Repeats every **10 minutes** until the task is marked complete.
- **4 Live Photos + Optional Live Video Proof:** Assigned roommate captures **4 live photos** (plus optional live video) via the mobile camera before **9:00 PM**, which marks the turn complete and stops reminders immediately.
- **Automatic ₹50 Fine:** If not completed by **9:00 PM**, a **₹50 fine** is automatically added under the member's name in the Fine Ledger (Admin can mark fines Paid or Waived).

---

## Quick Start (Windows)

1. Double-click `start_server.bat` **or** run in PowerShell:
   ```powershell
   .\.venv\Scripts\python.exe run.py
   ```
2. Open the printed URL in your browser (e.g. `http://127.0.0.1:5000` on your PC, or `http://<LAN-IP>:5000` on roommates' phones connected to the same hostel Wi-Fi).
3. **Default Admin Login (change this inside the Admin tab right after logging in!):**
   - Mobile Number: `9999999999`
   - PIN: `1234`

---

## Enabling Real SMS OTP & 24/7 Cloud Hosting

- Copy `.env.example` to `.env` and set `SMS_PROVIDER=fast2sms` (or `twilio`) along with your API credentials for real SMS OTPs and SMS alerts.
- To keep the site reachable 24 hours even when your laptop is off (and to enable HTTPS for Web Push Notifications & in-browser WebRTC camera on mobile phones), host this Flask app on any 24/7 Python host (e.g. Render, Railway, or a Linux VPS) or expose it via HTTPS reverse proxy.
- On mobile HTTP LAN (`http://192.168.x.x:5000`), use the **"📱 Or Use Phone Camera App"** button inside the Upload Proof modal to take 4 live photos + video directly with your phone's camera.

---

## Running Tests
```powershell
.\.venv\Scripts\python.exe -m pytest -v
```
