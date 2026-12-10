import socket
from app.config import Config
from app.main import create_app

app = create_app()


def get_lan_ip() -> str:
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"


if __name__ == "__main__":
    lan_ip = get_lan_ip()
    print("=" * 60)
    print("  Hostel Room Cleaning 24/7 Portal Running")
    print(f"  Local:   http://127.0.0.1:{Config.PORT}")
    print(f"  LAN/Mob: http://{lan_ip}:{Config.PORT}")
    print(f"  SMS Mode: {Config.SMS_PROVIDER.upper()} (see .env to configure Twilio/Fast2SMS)")
    print("=" * 60)
    app.run(host=Config.HOST, port=Config.PORT, threaded=True, use_reloader=False)
