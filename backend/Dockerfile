# باك إند DevAcademy (.NET 8) — صورة جاهزة لأي استضافة حاويات
# (Render / Railway / Fly.io / VPS). الأسرار والاتصال من متغيرات البيئة فقط.
FROM mcr.microsoft.com/dotnet/sdk:8.0 AS build
WORKDIR /src
COPY . .
RUN dotnet publish src/DevAcademy.API/DevAcademy.API.csproj -c Release -o /app/publish

FROM mcr.microsoft.com/dotnet/aspnet:8.0
WORKDIR /app
COPY --from=build /app/publish .
ENV ASPNETCORE_URLS=http://+:8080
EXPOSE 8080
# متغيرات مطلوبة عند التشغيل:
#   Jwt__Key=<مفتاح سري طويل>
#   ConnectionStrings__DefaultConnection=Server=...;Database=DevAcademyDb;...
#   Cors__Origins__0=https://ahmedhassan11510.github.io
#   Seed__AdminEmail / Seed__AdminPassword (لإنشاء حساب الأدمن أول مرة)
ENTRYPOINT ["dotnet", "DevAcademy.API.dll"]
