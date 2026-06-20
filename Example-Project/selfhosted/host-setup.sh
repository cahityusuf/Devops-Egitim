#!/usr/bin/env bash
# Self-hosted agent makinesinde (master1) TEK SEFER çalıştırılır.
# Amaç: .NET runtime + uygulama klasörü + systemd servisi.
set -e
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

# 1) ASP.NET Core 8 RUNTIME (SDK değil — sadece çalıştırmak için runtime yeter)
#    Dağıtımına göre Microsoft deposunu eklemen gerekebilir:
#    wget https://packages.microsoft.com/config/ubuntu/22.04/packages-microsoft-prod.deb -O /tmp/ms.deb
#    dpkg -i /tmp/ms.deb && apt-get update
apt-get install -y aspnetcore-runtime-8.0 || echo "Runtime'ı dağıtımına göre elle kur."

# 2) Uygulama klasörü
mkdir -p /var/www/example-app

# 3) systemd servisi
cp "$SCRIPT_DIR/example-app.service" /etc/systemd/system/example-app.service
systemctl daemon-reload
systemctl enable example-app

echo "dotnet yolu: $(command -v dotnet)"
echo ">> Bu yol /usr/bin/dotnet değilse example-app.service içindeki ExecStart'ı güncelle, sonra: systemctl daemon-reload"
echo "Kurulum tamam. İlk deploy'u pipeline ile yap."
