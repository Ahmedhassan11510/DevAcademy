# فرونت DevAcademy (Angular) — بديل لاستضافة الفرونت بحاوية بدل GitHub Pages.
# عنوان الباك إند يمرر وقت البناء: --build-arg API_URL=https://.../api
FROM node:20-alpine AS build
WORKDIR /src
COPY package*.json ./
RUN npm ci
COPY . .
ARG API_URL=http://localhost:5080/api
RUN sed -i "s|http://localhost:5080/api|$API_URL|" src/environments/environment.ts \
 && npx ng build

FROM nginx:alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /src/dist/dev-academy/browser /usr/share/nginx/html
EXPOSE 80
