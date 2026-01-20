FROM nginx:alpine

# Copiamos la web
COPY index.html /usr/share/nginx/html/index.html

# Config Nginx para servir el frontend y proxy a backend
RUN printf '%s\n' \
'server {' \
'  listen 80;' \
'  server_name _;' \
'' \
'  location / {' \
'    root /usr/share/nginx/html;' \
'    try_files $uri /index.html;' \
'  }' \
'' \
'  location /api/ {' \
'    proxy_pass http://backend:8000;' \
'    proxy_set_header Host $host;' \
'    proxy_set_header X-Real-IP $remote_addr;' \
'  }' \
'}' \
> /etc/nginx/conf.d/default.conf

EXPOSE 80
