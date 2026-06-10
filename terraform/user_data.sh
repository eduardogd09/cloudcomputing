#!/bin/bash
set -euxo pipefail

dnf update -y
dnf install -y docker
systemctl enable --now docker

mkdir -p /opt/mercantis/html

cat > /opt/mercantis/html/index.html <<'HTML'
${index_html}
HTML

cat > /opt/mercantis/html/styles.css <<'CSS'
${styles_css}
CSS

cat > /opt/mercantis/html/script.js <<'JS'
${script_js}
JS

docker rm -f mercantis-mvp || true
docker run -d \
  --name mercantis-mvp \
  --restart unless-stopped \
  -p 80:80 \
  -v /opt/mercantis/html:/usr/share/nginx/html:ro \
  nginx:stable-alpine
