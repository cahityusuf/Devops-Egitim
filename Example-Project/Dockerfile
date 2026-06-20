# ---- 1. Aşama: Build (SDK imajı — derleme ve publish burada) ----
FROM mcr.microsoft.com/dotnet/sdk:8.0 AS build
WORKDIR /src

# Önce sadece csproj'leri kopyala -> restore katmanı cache'lenir (kod değişince restore tekrar çalışmaz)
COPY ["src/Example.Web/Example.Web.csproj", "src/Example.Web/"]
RUN dotnet restore "src/Example.Web/Example.Web.csproj"

# Geri kalan kaynağı kopyala ve publish et
COPY . .
RUN dotnet publish "src/Example.Web/Example.Web.csproj" \
    -c Release -o /app/publish /p:UseAppHost=false

# ---- 2. Aşama: Runtime (ince aspnet imajı — sadece çalıştırmak için) ----
FROM mcr.microsoft.com/dotnet/aspnet:8.0 AS final
WORKDIR /app

# curl: docker-compose healthcheck'inin /health'i sorgulaması için (k8s httpGet probe'u gerektirmez)
RUN apt-get update \
    && apt-get install -y --no-install-recommends curl \
    && rm -rf /var/lib/apt/lists/*

# Pipeline build numarasını --build-arg APP_VERSION=... ile buraya basar.
# Uygulama bu değeri App__Version ortam değişkeninden okuyup ana sayfada gösterir.
ARG APP_VERSION=local-dev
ENV App__Version=$APP_VERSION

# Konteyner içinde HTTP 8080 dinle (TLS ingress/load balancer'da sonlanır)
ENV ASPNETCORE_URLS=http://+:8080
EXPOSE 8080

COPY --from=build /app/publish .
ENTRYPOINT ["dotnet", "Example.Web.dll"]
