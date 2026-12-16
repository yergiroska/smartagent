# Etapa 1: compilar React con Node
FROM node:22-alpine AS build
WORKDIR /app

# Primero solo las dependencias (se reutilizan si no cambian)
COPY package.json package-lock.json ./
RUN npm ci

# Después el código, y compilar (usa .env.production → VITE_API_URL=/api)
COPY . .
RUN npm run build

# Etapa 2: servir los archivos compilados con Caddy
FROM caddy:2-alpine
COPY Caddyfile /etc/caddy/Caddyfile
COPY --from=build /app/dist /srv
EXPOSE 80