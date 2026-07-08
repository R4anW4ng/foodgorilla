# ============================================================
# FoodGorilla Frontend — Presentation Layer (React + Vite)
# Dev-friendly image: runs the Vite dev server with hot reload.
# For production, switch to a two-stage build (npm run build → nginx).
# ============================================================
FROM node:20-alpine

WORKDIR /app

# Install dependencies first so this layer is cached between code changes
COPY package.json ./
RUN npm install

COPY . .

EXPOSE 5173

# --host makes the dev server reachable from outside the container
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]
