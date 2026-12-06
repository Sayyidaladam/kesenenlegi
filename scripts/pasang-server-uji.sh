#!/usr/bin/env bash
# Pasang server uji Docassemble Kesenen Legi pada Ubuntu 24.04 (Oracle Ampere A1).
# Jalankan sebagai pengguna ubuntu dengan sudo, sesudah sub-domain
# mengarah ke IP publik instance. Pemakaian:
#   bash pasang-server-uji.sh uji-kesenenlegi.duckdns.org
set -euo pipefail

HOSTNAME_UJI="${1:?isi nama host, mis. uji-kesenenlegi.duckdns.org}"

echo "== Perbarui sistem dan pasang Docker =="
sudo apt-get update -y
sudo apt-get install -y ca-certificates curl
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu $(. /etc/os-release && echo "$VERSION_CODENAME") stable" \
  | sudo tee /etc/apt/sources.list.d/docker.list >/dev/null
sudo apt-get update -y
sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
sudo usermod -aG docker "$USER"

echo "== Buka port 80/443 pada firewall host =="
sudo iptables -I INPUT -p tcp --dport 80 -j ACCEPT
sudo iptables -I INPUT -p tcp --dport 443 -j ACCEPT
sudo apt-get install -y iptables-persistent
sudo netfilter-persistent save

echo "== Siapkan volume cadangan dan image Docassemble =="
sudo docker volume create dabackup
if sudo docker pull jhpyle/docassemble; then
  IMAGE="jhpyle/docassemble"
else
  echo "Image arm64 resmi tidak tersedia; membangun image sendiri (30-90 menit)..."
  cd /tmp
  git clone --depth 1 https://github.com/jhpyle/docassemble-os.git
  sudo docker build -t jhpyle/docassemble-os docassemble-os
  git clone --depth 1 https://github.com/jhpyle/docassemble.git
  sudo docker build -t jhpyle/docassemble docassemble
  IMAGE="jhpyle/docassemble"
fi

echo "== Jalankan Docassemble =="
sudo docker rm -f docassemble 2>/dev/null || true
sudo docker run -d --name docassemble --restart always --stop-timeout 600 \
  -p 80:80 -p 443:443 \
  -v dabackup:/usr/share/docassemble/backup \
  --env DAHOSTNAME="$HOSTNAME_UJI" \
  --env DAHTTPS=true \
  --env DATIMEZONE=Asia/Jakarta \
  "$IMAGE"

echo "== Menunggu Docassemble siap =="
for i in $(seq 1 60); do
  if curl -sk "https://$HOSTNAME_UJI/" -o /dev/null; then
    echo "Docassemble menjawab di https://$HOSTNAME_UJI/"
    break
  fi
  sleep 10
done
sudo docker ps --filter name=docassemble
echo "Selesai. Langkah berikutnya: penyiapan awal Docassemble (akun"
echo "administrator, pendaftaran publik mati), pasang paket"
echo "docassemble.kesenenlegi dari GitHub, lalu uji tiga skenario konektor."
