# Daemonless

Native FreeBSD OCI container images, multi-service stacks, and network appliances.

**No Linux VM required.** Run containers directly on FreeBSD using [fjord](https://fjord.daemonless.io), Podman (`ocijail`), AppJail, or any OCI-compliant runtime.

## Features

- **One Process per Container** - Direct process execution via `base-exec` so your runtime manages restarts, stops, and logs, with `base-rcd` (`rcd`) for multi-service appliances
- **Multi-Runtime** - Works across [fjord](https://fjord.daemonless.io), Podman + `ocijail`, and AppJail
- **PUID/PGID Support** - Seamless permission mapping for ZFS datasets and bind mounts
- **Multiple Tags & Architectures** - Choose between upstream releases (`:latest`), quarterly FreeBSD packages (`:pkg`), or rolling packages (`:pkg-latest`), with `amd64` and `aarch64` support
- **Automated CI/CD & SBOMs** - Every image is built, integration-tested on FreeBSD, signed, and published with SBOMs

## Available Images


### Automation & Comms

| Image | Description |
|-------|-------------|
| [Bichon](https://github.com/daemonless/bichon) | A lightweight, high-performance Rust email archiver with WebUI. |
| [Eclipse Mosquitto](https://github.com/daemonless/mosquitto) | Open-source Eclipse Mosquitto MQTT broker with WebSockets support for IoT and smart home messaging (Home Assistant, Zigbee2MQTT, Node-RED). |
| [Homepage](https://github.com/daemonless/homepage) | Modern, fully static, fast, secure and highly customizable application dashboard with integrations for over 100 services. |
| [Node-RED](https://github.com/daemonless/node-red) | Low-code programming for event-driven applications on FreeBSD. |
| [Prosody](https://github.com/daemonless/prosody) | Lightweight XMPP chat server, easy to set up and extend. |
| [Stalwart](https://github.com/daemonless/stalwart) | Stalwart Mail Server is an open-source mail server solution with JMAP, IMAP4, POP3, and SMTP support and a wide range of modern features. It is written in Rust and designed to be secure, fast, robust and scalable. |
| [Tuwunel](https://github.com/daemonless/tuwunel) | High-performance Matrix homeserver written in Rust with embedded RocksDB storage, built from upstream source for FreeBSD. |


### Base

| Image | Description |
|-------|-------------|
| [Arr Base](https://github.com/daemonless/arr-base) | Shared base image for *Arr applications (Radarr, Sonarr, Lidarr, Prowlarr) containing common dependencies. |
| [Arr Base (exec)](https://github.com/daemonless/arr-base-exec) | Shared base image for *Arr applications (Radarr, Sonarr, Lidarr, Prowlarr) containing common dependencies, built on base-exec (single process, no supervisor). |
| [FreeBSD Base](https://github.com/daemonless/base) | FreeBSD base image with s6 supervision |
| [FreeBSD Base (exec)](https://github.com/daemonless/base-exec) | FreeBSD base image for single-process containers: /init runs the setup, then execs the app; runs as root (PUID/PGID) or any user (podman --user, Kubernetes runAsUser) |
| [FreeBSD Base (rcd)](https://github.com/daemonless/base-rcd) | FreeBSD base image for multi-service containers, supervised by rcd(8) units in /usr/local/etc/rcd.d (PUID/PGID) |
| [FreeBSD Base Core](https://github.com/daemonless/base-core) | Minimal FreeBSD base image without service supervision. Foundation for CLI tools and non-daemon containers. |
| [GUI Base](https://github.com/daemonless/gui-base) | Shared FreeBSD base image for web-streamed desktop applications using Xpra HTML5, Openbox, PulseAudio, and Nginx. |
| [Nginx Base](https://github.com/daemonless/nginx-base) | Shared base image for Nginx-based applications. |
| [Node.js](https://github.com/daemonless/node) | JavaScript runtime built on Chrome's V8 engine, with npm included for building and running Node.js applications. |
| [Python](https://github.com/daemonless/python) | Python is an interpreted object-oriented programming language, and is often compared to Tcl, Perl or Scheme. |


### Databases

| Image | Description |
|-------|-------------|
| [ClickHouse](https://github.com/daemonless/clickhouse) | ClickHouse is an open-source column-oriented database management system that allows generating analytical data reports in real time. |
| [CloudNativePG](https://github.com/daemonless/cloudnative-pg) | CloudNativePG Kubernetes operator for managing highly available PostgreSQL clusters natively on FreeBSD Kubernetes. |
| [CouchDB](https://github.com/daemonless/couchdb) | Seamless multi-primary syncing JSON document database with an HTTP API, MapReduce views, and Couch Replication Protocol support. |
| [Immich PostgreSQL](https://github.com/daemonless/immich-postgres) | PostgreSQL with pgvector and vectorchord extensions required by Immich for vector similarity search. Defaults to PostgreSQL 14 (:latest), PostgreSQL 18 (:18) and PostgreSQL 19 (:19) available. |
| [MariaDB](https://github.com/daemonless/mariadb) | Drop-in replacement for MySQL built by the original authors — extends core MySQL functionality with alternate storage engines, server optimizations, and patches. |
| [Memcached](https://github.com/daemonless/memcached) | High-performance distributed memory object caching system for speeding up dynamic web applications by reducing database load. |
| [OpenSearch](https://github.com/daemonless/opensearch) | Open-source distributed search and analytics engine for log analytics, real-time application monitoring, and full-text search. |
| [PostgreSQL](https://github.com/daemonless/postgres) | The World's Most Advanced Open Source Relational Database on FreeBSD. |
| [PostgreSQL (CloudNativePG)](https://github.com/daemonless/cnpg-postgres) | PostgreSQL on FreeBSD, compatible with the CloudNativePG Kubernetes operator. Includes pgvector, pgaudit, and pg_failover_slots. |
| [Redis](https://github.com/daemonless/redis) | Redis key-value store on FreeBSD. |


### DevOps

| Image | Description |
|-------|-------------|
| [Playwright](https://github.com/daemonless/playwright) | Playwright (Chromium) on FreeBSD. Use as a base image for running browser tests. |
| [Sylve](https://github.com/daemonless/sylve) | Modern, open-source management platform for FreeBSD managing Virtual Machines (Bhyve), Jails, and ZFS storage. |
| [Woodpecker CI](https://github.com/daemonless/woodpecker) | Lightweight CI/CD pipeline server with a built-in agent, integrating with Forgejo, Gitea, GitHub, and GitLab for automated builds and deployments. |
| [code-server](https://github.com/daemonless/code-server) | VS Code in the browser — run a full development environment on your FreeBSD server and access it from anywhere. |


### Media & Photos

| Image | Description |
|-------|-------------|
| [Audiobookshelf](https://github.com/daemonless/audiobookshelf) | Self-hosted audiobook and podcast server. |
| [BirdNET-Go](https://github.com/daemonless/birdnet-go) | Self-hosted realtime soundscape analyzer for birds and wildlife powered by BirdNET, ONNX Runtime, and OpenVINO. |
| [Emby](https://github.com/daemonless/emby) | Personal media server with apps on just about every device. |
| [Grimmory](https://github.com/daemonless/grimmory) | Self-hosted digital library — successor to BookLore, with smart shelves, metadata, Kobo/KOReader sync, OPDS support, and a built-in reader. |
| [Immich-Cli](https://github.com/daemonless/immich-cli) |  |
| [Navidrome](https://github.com/daemonless/navidrome) | Modern Music Server and Streamer compatible with Subsonic/Airsonic. |
| [NodeCast TV](https://github.com/daemonless/nodecast-tv) | Self-hosted web IPTV player for Live TV, Movies, and Series from Xtream Codes or M3U providers with EPG, server-side favorites, and FFmpeg transcoding. |
| [PerchFrame](https://github.com/daemonless/perchframe) | Living backyard bird picture frame and multi-frame display hub for BirdNET-Go, BirdNET-Pi, BirdWeather, and Frigate, with four curated art packs and a built-in WebUSB Android Kiosk flasher. |
| [go2rtc](https://github.com/daemonless/go2rtc) | Ultimate camera streaming application with support for RTSP, RTMP, HTTP-FLV, WebRTC, MSE, HLS, MP4, MJPEG, HomeKit, and FFmpeg. |


### Media Automation

| Image | Description |
|-------|-------------|
| [ReadMeABook](https://github.com/daemonless/readmeabook) | Audiobook request and management platform with AI recommendations. |
| [SABnzbd](https://github.com/daemonless/sabnzbd) | Free and easy binary newsreader that automates the downloading and processing of Usenet content. |
| [Transmission with WireGuard](https://github.com/daemonless/transmission-wireguard) | Transmission BitTorrent client with built-in WireGuard VPN support. |


### Monitoring

| Image | Description |
|-------|-------------|
| [Beszel](https://github.com/daemonless/beszel) | Lightweight server monitoring hub with historical data, container stats, and alerts. |
| [LibreNMS](https://github.com/daemonless/librenms) | LibreNMS is an autodiscovering PHP/MySQL/SNMP based network monitoring which includes support for a wide range of network hardware and operating systems including Cisco, Linux, FreeBSD, Juniper, Brocade, Foundry, HP and many more. |
| [Loki](https://github.com/daemonless/loki) | Horizontally-scalable, highly-available, multi-tenant log aggregation system inspired by Prometheus. |
| [MeshCentral](https://github.com/daemonless/meshcentral) | Open-source, self-hosted remote device monitoring and management server with web-based remote desktop, terminal, and file access. |
| [OpenObserve](https://github.com/daemonless/openobserve) | Open source observability platform for logs, metrics, traces, RUM (web, android, ios), Session replay, pipelines, SLO and LLM observability. |
| [Plausible Analytics](https://github.com/daemonless/plausible) | Privacy-first web analytics: one lightweight script, no cookies, a dashboard anyone can read. Runs with PostgreSQL and ClickHouse. |
| [Uptime Kuma](https://github.com/daemonless/uptime-kuma) | Self-hosted uptime monitoring tool with a beautiful dashboard, status pages, and multi-channel notifications. |
| [VictoriaMetrics](https://github.com/daemonless/victoriametrics) | VictoriaMetrics is a fast, cost-effective, and scalable time-series database and monitoring solution. It is a drop-in replacement for Prometheus storage with low memory usage. |


### Networking

| Image | Description |
|-------|-------------|
| [AdGuardHome Sync](https://github.com/daemonless/adguardhome-sync) | Sync AdGuardHome configuration to replica instances. |
| [Daemonless Reverse Proxy](https://github.com/daemonless/reverse-proxy) | Give every app on your network a real name with HTTPS: radarr.home.lan instead of 192.168.1.20:7878. Set up in a browser, no config files. |
| [Headscale](https://github.com/daemonless/headscale) | An open source, self-hosted implementation of the Tailscale control server. |
| [NetBox](https://github.com/daemonless/netbox) | Network source of truth (IPAM/DCIM), built from the upstream NetBox release. |
| [Technitium DNS Server](https://github.com/daemonless/technitium-dns) | Authoritative and recursive DNS server with network-wide ad blocking, DNS-over-HTTPS, DNS-over-TLS, built-in DHCP, and a web console. |
| [UniFi OS Server](https://github.com/daemonless/unifi-os-server) | Highly experimental: Ubiquiti UniFi OS Server on FreeBSD — runs the full UniFi management stack (unifi-core, UniFi Network) using FreeBSD jails and linuxulator. |


### Productivity & Docs

| Image | Description |
|-------|-------------|
| [AFFiNE](https://github.com/daemonless/affine) | AFFiNE is an open-source, privacy-first, local-first knowledge management and collaboration tool. |
| [Actual Budget](https://github.com/daemonless/actual) | Self-hosted personal finance sync server (Actual Budget) on FreeBSD. |
| [AgenDAV](https://github.com/daemonless/agendav) | A self-hosted CalDAV web client with a modern Google Calendar-like interface. Ships with an optional built-in Radicale CalDAV server or connects to your own (Radicale, Baikal, Nextcloud, DAViCal), with SQLite, PostgreSQL, MariaDB, or your own database. |
| [ERPNext](https://github.com/daemonless/erpnext) | Open source ERP: accounting, inventory, manufacturing, CRM, HR and projects, built on the Frappe framework. |
| [FreshRSS](https://github.com/daemonless/freshrss) | A self-hosted RSS and Atom feed aggregator with Google Reader and Fever API support. |
| [Heimdall](https://github.com/daemonless/heimdall) | An Application dashboard and launcher — organize all your web apps and services in one place. |
| [LanguageTool](https://github.com/daemonless/languagetool) | LanguageTool is an open-source proofreading tool for English, French, German, Spanish, Portuguese, Dutch, and many other languages. It detects grammar, style, and spelling errors that a simple spell checker cannot find, such as subject-verb agreement problems, incorrect articles, and commonly confused words. |
| [Mealie](https://github.com/daemonless/mealie) | Intuitive self-hosted recipe management app designed to be the best recipe management experience on the web. |
| [NocoDB](https://github.com/daemonless/nocodb) | Free and self-hostable Airtable alternative — turn any database into a smart spreadsheet. |
| [ONLYOFFICE Document Server](https://github.com/daemonless/onlyoffice) | Standalone collaborative document, spreadsheet, and presentation editors (.docx, .xlsx, .pptx) for Nextcloud, Seafile, OwnCloud, and other WOPI/API hosts. For a complete office portal with users, files, Projects, CRM, and Calendar, see ONLYOFFICE Workspace. |
| [Papra](https://github.com/daemonless/papra) | Minimalist self-hosted document management platform (Paperless alternative) on FreeBSD. |
| [SearXNG](https://github.com/daemonless/searxng) | Privacy-respecting, hackable metasearch engine aggregating results from over 70 search services. |
| [SparkyFitness](https://github.com/daemonless/sparkyfitness) | Self-hosted privacy-first fitness tracker on FreeBSD. |
| [Starbase 80](https://github.com/daemonless/starbase-80) | A nice looking static homepage and app grid for your services and links, with zero client-side JavaScript and instant page loads. |
| [Weavestream](https://github.com/daemonless/weavestream) | Open-source, self-hosted IT documentation and asset management platform built around a relational knowledge model. |
| [Zensical](https://github.com/daemonless/zensical) | Zensical is a modern static site generator designed to simplify building and maintaining project documentation.  It's built by the creators of Material for MkDocs and shares the same core design principles and philosophy - batteries included, easy to use, with powerful customization options. |


### Security

| Image | Description |
|-------|-------------|
| [Anubis](https://github.com/daemonless/anubis) | Weighs the soul of incoming HTTP requests using browser-based proof-of-work challenges to protect web apps from AI scrapers. |
| [ClamAV](https://github.com/daemonless/clamav) | Open-source anti-virus engine: clamd scans files and mail over TCP, with freshclam keeping signatures current. |
| [CrowdSec](https://github.com/daemonless/crowdsec) | Open-source collaborative intrusion detection and prevention engine (IDS/IPS and AppSec WAF) with crowdsourced threat intelligence. |
| [Keycloak](https://github.com/daemonless/keycloak) | Open source identity and access management with single sign-on, OpenID Connect, OAuth 2.0 and SAML. |
| [OpenBao](https://github.com/daemonless/openbao) | Open-source secrets management, encryption, PKI, and key management server (Linux Foundation MPL-2.0 fork of HashiCorp Vault). |


### Storage & Backup

| Image | Description |
|-------|-------------|
| [FileBrowser Quantum](https://github.com/daemonless/filebrowser-quantum) | Self-hosted web file manager with fast indexed search, granular share controls, and modern authentication (OIDC, LDAP, 2FA). |
| [OpenCloud](https://github.com/daemonless/opencloud) | OpenCloud is a modern file-sync and share platform. |


### Development

| Image | Description |
|-------|-------------|
| [Hugo](https://github.com/daemonless/hugo) | Fast and flexible static site generator — builds your entire site at creation time rather than on each request. |


### Downloaders

| Image | Description |
|-------|-------------|
| [Transmission](https://github.com/daemonless/transmission) | Lightweight BitTorrent client with a web UI for managing torrent downloads. |
| [qBittorrent](https://github.com/daemonless/qbittorrent) | Fast, stable BitTorrent client with a feature-rich web UI. Supports DHT, PEX, encryption, magnet links, RSS, IP filtering, and remote management. |


### Infrastructure

| Image | Description |
|-------|-------------|
| [Authelia](https://github.com/daemonless/authelia-server) | Authelia on FreeBSD. |
| [Cloudflared](https://github.com/daemonless/cloudflared) | Tunneling daemon that proxies any local webserver through the Cloudflare network without DNS records or firewall changes. |
| [Daemonless pkg cache](https://github.com/daemonless/pkg-cache) | Managed FreeBSD pkg caching appliance — proxies pkg.FreeBSD.org to speed up package fetches across image builds and insulate them from upstream rate limits/outages. |
| [Forgejo](https://github.com/daemonless/forgejo) | Forgejo is a self-hosted lightweight software forge |
| [Forgejo Runner](https://github.com/daemonless/forgejo-runner) | Runs Forgejo Actions jobs natively on FreeBSD, inside the container, for a Forgejo instance. |
| [Gitea](https://github.com/daemonless/gitea) | Lightweight self-hosted Git service — a community managed fork of Gogs written in Go. |
| [HAProxy](https://github.com/daemonless/haproxy) | Reliable, high performance TCP/HTTP load balancer and reverse proxy. |
| [Nginx](https://github.com/daemonless/nginx) | Nginx web server on base-exec: serves a site, or fronts another container in a stack. Logs go to the container's output. |
| [Nginx + PHP-FPM](https://github.com/daemonless/nginx-php-fpm) | Nginx with PHP-FPM, composer and the PHP extensions from ports, for running your own PHP sites. |
| [OpenSSH Server](https://github.com/daemonless/openssh-server) | SSH and SFTP into a container: one user, key or password login, optional sudo. |
| [Pocket ID](https://github.com/daemonless/pocket-id) | Simple OpenID Connect and OAuth 2.0 provider that lets users sign in to your applications with passkeys. |
| [Tailscale](https://github.com/daemonless/tailscale) | Zero-config mesh VPN built on WireGuard — securely connect your devices without port forwarding or firewall changes. |
| [Traefik](https://github.com/daemonless/traefik) | Modern HTTP reverse proxy and load balancer on FreeBSD. |
| [lldap](https://github.com/daemonless/lldap) | This project is a lightweight authentication server that provides an opinionated, simplified LDAP interface for authentication. |
| [zot](https://github.com/daemonless/zot) | Production-ready, vendor-neutral OCI image registry with a web UI, image search and vulnerability scanning. |


### Media Management

| Image | Description |
|-------|-------------|
| [Bazarr](https://github.com/daemonless/bazarr) | Bazarr is a companion application to Sonarr and Radarr. It manages and downloads subtitles based on your requirements. You define your preferences by TV show or movie and Bazarr takes care of everything for you. |
| [Dispatcharr](https://github.com/daemonless/dispatcharr) | Dispatcharr — stream dispatching and channel management. |
| [Lidarr](https://github.com/daemonless/lidarr) | Music collection manager for Usenet and BitTorrent users — monitors RSS feeds, grabs, sorts, and renames tracks from your favorite artists. |
| [Prowlarr](https://github.com/daemonless/prowlarr) | Indexer manager and proxy for Sonarr, Radarr, and other *arr applications — centralizes indexer configuration across your media stack. |
| [Radarr](https://github.com/daemonless/radarr) | Automated movie collection manager that monitors, grabs, and manages your movie library via Usenet and BitTorrent. |
| [Seerr](https://github.com/daemonless/seerr) | Unified media request management (Plex, Jellyfin, Emby) on FreeBSD. |
| [Sonarr](https://github.com/daemonless/sonarr) | Automated TV series collection manager that monitors, grabs, and manages your TV library via Usenet and BitTorrent. |


### Media Servers

| Image | Description |
|-------|-------------|
| [Calibre-Web](https://github.com/daemonless/calibre-web) | Calibre-Web is a web app providing a clean interface for browsing, reading, and downloading eBooks using an existing or new Calibre database. |
| [IPTVnator](https://github.com/daemonless/iptvnator) | Cross-platform IPTV player web app supporting M3U/M3U8 playlists, Xtream Codes, and Stalker portals. |
| [Jellyfin](https://github.com/daemonless/jellyfin) | Volunteer-built media solution that puts you in control — stream to any device from your own server, with no strings attached. |
| [Plex Media Server](https://github.com/daemonless/plex) | Personal media server that organizes and streams your movie, TV, and music collections to all your devices. |
| [RetroAssembly](https://github.com/daemonless/retroassembly) | Personal retro game collection cabinet in your browser. Play NES, SNES, Genesis, GBA, and more. |
| [Stump](https://github.com/daemonless/stump) | A free and open source comics, manga and digital book server with OPDS support. |
| [Tautulli](https://github.com/daemonless/tautulli) | Monitoring and tracking tool for Plex Media Server — tracks what is being watched, who is watching, and when. |
| [Ubooquity](https://github.com/daemonless/ubooquity) | Free, lightweight home server for your comics and ebooks (EPUB, MOBI, PDF, CBZ, CBR) with OPDS support and a web reader. |


### Network

| Image | Description |
|-------|-------------|
| [AdGuard Home](https://github.com/daemonless/adguardhome) | Network-wide ad and tracker blocking DNS server. Covers all devices on your network with no client-side software — includes DoH, DoT, DoQ, and a built-in DHCP server. |
| [Blocky](https://github.com/daemonless/blocky) | Fast and lightweight DNS proxy and ad-blocker for the local network, on FreeBSD. |
| [Caddy](https://github.com/daemonless/caddy) | Fast, multi-platform web server and reverse proxy with automatic HTTPS, written in Go. |
| [Garage](https://github.com/daemonless/garage) | Lightweight, geo-distributed S3-compatible object storage service designed for self-hosting on commodity hardware. |
| [Grafana](https://github.com/daemonless/grafana) | Grafana is an open source and composable observability and data visualization platform. Visualize metrics, logs, and traces from multiple sources like Prometheus, Loki, Elasticsearch, InfluxDB, Postgres and many more. |
| [RustFS](https://github.com/daemonless/rustfs) | High-performance, distributed S3-compatible object storage system written in Rust with an integrated web management console. |
| [Samba](https://github.com/daemonless/samba) | SMB/CIFS file sharing and Active Directory compatible Domain Controller for FreeBSD. |
| [SeaweedFS](https://github.com/daemonless/seaweedfs) | SeaweedFS is a fast distributed storage system for blobs, objects, files, and a data lake, scaling to billions of files. It provides an S3 API, POSIX FUSE mount, WebDAV, and a Filer with cross-cluster active-active replication. |
| [Syncthing](https://github.com/daemonless/syncthing) | Syncthing replaces proprietary sync and cloud services with something open, trustworthy and decentralized. Your data is your data alone and you deserve to choose where it is stored, if it is shared with some third party and how it's transmitted over the Internet. |


### Photos & Media

| Image | Description |
|-------|-------------|
| [Crafting Apps](https://github.com/daemonless/crafting-apps) | ArtCraft's sixteen open-source, clean-room creative and office apps (PhotoCraft, VectorCraft, FilmCraft, LightCraft, PdfCraft, EffectCraft, DesignCraft, WordCraft, GridCraft, DeckCraft, FigCraft, SoundCraft, CADCraft, Craft Anything, TextureCraft, MaterialCraft) as WebAssembly web apps. Pick the ones you want. |
| [EffectCraft](https://github.com/daemonless/effectcraft) | Open-source, clean-room reimplementation of Adobe After Effects in Rust, served as a WebAssembly web app on FreeBSD. |
| [FilmCraft](https://github.com/daemonless/filmcraft) | Open-source, clean-room reimplementation of Adobe Premiere Pro in Rust, served as a WebAssembly web app on FreeBSD. |
| [Immich](https://github.com/daemonless/immich) | High performance self-hosted photo and video management solution. |
| [Immich Machine Learning](https://github.com/daemonless/immich-ml) | Machine learning service for Immich — handles facial recognition, image classification, and semantic search using ONNX models. |
| [Immich Public Proxy](https://github.com/daemonless/immich-public-proxy) | Share Immich photos and albums publicly without exposing the Immich instance itself. |
| [Immich Server](https://github.com/daemonless/immich-server) | Self-hosted photo and video backup and management server with web UI, mobile sync, and shared albums. |
| [LightCraft](https://github.com/daemonless/lightcraft) | Open-source, clean-room reimplementation of Adobe Lightroom in Rust, served as a WebAssembly web app on FreeBSD. |
| [MaterialCraft](https://github.com/daemonless/materialcraft) | Open-source procedural materials in Rust: build tileable PBR materials in a node graph and export the maps for any engine, served as a WebAssembly web app on FreeBSD. |
| [PhotoCraft](https://github.com/daemonless/photocraft) | Open-source, clean-room reimplementation of Adobe Photoshop in Rust, served as a WebAssembly web app on FreeBSD. |
| [SoundCraft](https://github.com/daemonless/soundcraft) | Open-source, clean-room reimplementation of Avid Pro Tools in Rust, served as a WebAssembly web app on FreeBSD. |
| [TextureCraft](https://github.com/daemonless/texturecraft) | Open-source 3D texture painting in Rust: paint PBR materials onto models in layers and export textures for any engine, served as a WebAssembly web app on FreeBSD. |
| [VectorCraft](https://github.com/daemonless/vectorcraft) | Open-source, clean-room reimplementation of Adobe Illustrator in Rust, served as a WebAssembly web app on FreeBSD. |


### Productivity

| Image | Description |
|-------|-------------|
| [Baby Buddy](https://github.com/daemonless/babybuddy) | Baby Buddy helps caregivers track sleep, feedings, diaper changes, tummy time and more, to learn about and predict baby's needs without (as much) guess work. |
| [Bulwark Webmail](https://github.com/daemonless/bulwark-webmail) | Modern self-hosted webmail client for Stalwart Mail Server, powered by JMAP. |
| [CADCraft](https://github.com/daemonless/cadcraft) | Open-source, clean-room AutoCAD-style computer-aided design and drafting in Rust, served as a WebAssembly web app on FreeBSD. |
| [Craft Anything](https://github.com/daemonless/craft-anything) | See how any website, app or game works, then have AI build your own version; an open-source, clean-room engine in pure Rust, served as a WebAssembly web app on FreeBSD. |
| [DeckCraft](https://github.com/daemonless/deckcraft) | Open-source, clean-room reimplementation of Microsoft PowerPoint in Rust, served as a WebAssembly web app on FreeBSD. |
| [DesignCraft](https://github.com/daemonless/designcraft) | Open-source, clean-room reimplementation of Adobe InDesign in Rust, served as a WebAssembly web app on FreeBSD. |
| [FigCraft](https://github.com/daemonless/figcraft) | Open-source, clean-room Figma-style interface design and prototyping in Rust, served as a WebAssembly web app on FreeBSD. |
| [GridCraft](https://github.com/daemonless/gridcraft) | Open-source, clean-room spreadsheet in Rust, served as a WebAssembly web app on FreeBSD. |
| [Kaneo](https://github.com/daemonless/kaneo) | Open-source project management and Kanban board platform built for speed and simplicity. |
| [Memos](https://github.com/daemonless/memos) | Open-source, self-hosted note-taking app that brings your everyday thoughts together in a personal timeline. |
| [ONLYOFFICE Workspace](https://github.com/daemonless/onlyoffice-workspace) | Self-hosted collaborative office workspace combining Documents, Projects, CRM, Mail, Calendar, People, Control Panel, and real-time ONLYOFFICE Document Server editors. |
| [Outline](https://github.com/daemonless/outline) | A fast, collaborative knowledge base for your team, with rich-text documents, nested collections and full-text search. |
| [PdfCraft](https://github.com/daemonless/pdfcraft) | Open-source, clean-room reimplementation of Adobe Acrobat in Rust, served as a WebAssembly web app on FreeBSD. |
| [Radicale](https://github.com/daemonless/radicale) | Radicale is a lightweight CalDAV (calendar, todo-lists) and CardDAV (contacts) server. |
| [SolidCraft](https://github.com/daemonless/solidcraft) | Open-source, clean-room parametric 3D CAD application in pure Rust, served as a WebAssembly web app on FreeBSD. |
| [Superset](https://github.com/daemonless/superset) | Modern data exploration and visualization platform — build charts, dashboards, and SQL-driven analytics on top of your databases. |
| [Trek](https://github.com/daemonless/trek) | Self-hosted travel/trip planner with real-time collaboration, interactive maps, PWA support, SSO, budgets, and packing lists. |
| [Vikunja](https://github.com/daemonless/vikunja) | Vikunja is an open-source, self-hostable to-do app. It helps you organize your tasks and projects with features like list, kanban, gantt, and table views - all while keeping your data under your control. |
| [Wagtail](https://github.com/daemonless/wagtail) | Wagtail is an open source content management system built on Django, with a strong community and commercial support. It's focused on user experience, and offers precise control for designers and developers. |
| [Weavestream API](https://github.com/daemonless/weavestream-api) | Backend REST API and MCP server for Weavestream, an open-source self-hosted IT documentation and asset management platform. |
| [Weavestream Web](https://github.com/daemonless/weavestream-web) | Next.js web UI for Weavestream, an open-source self-hosted IT documentation and asset management platform. |
| [Weavestream Worker](https://github.com/daemonless/weavestream-worker) | Background queue worker and scheduled task runner for Weavestream, an open-source self-hosted IT documentation and asset management platform. |
| [WordCraft](https://github.com/daemonless/wordcraft) | Open-source, clean-room reimplementation of Microsoft Word in Rust, served as a WebAssembly web app on FreeBSD. |
| [Yarr](https://github.com/daemonless/yarr) | Yet another RSS reader: lightweight, single-binary self-hosted web-based feed aggregator. |


### Utilities

| Image | Description |
|-------|-------------|
| [Backrest](https://github.com/daemonless/backrest) | Backrest is a web-accessible backup solution built on top of restic. Backrest provides a WebUI which wraps the restic CLI and makes it easy to create repos, browse snapshots, and restore files. Additionally, Backrest can run in the background and take an opinionated approach to scheduling snapshots and orchestrating repo health operations. |
| [FFmpeg](https://github.com/daemonless/ffmpeg) | FFmpeg CLI (audio/video transcoding) on FreeBSD. |
| [Glance](https://github.com/daemonless/glance) | Fast, lightweight self-hosted dashboard that puts all your feeds and widgets in one place, configured through a single YAML file. |
| [Home Assistant](https://github.com/daemonless/home-assistant) | Open source home automation that puts local control and privacy first. |
| [Jellyfin FFmpeg](https://github.com/daemonless/jellyfin-ffmpeg) | FFmpeg with the Jellyfin patch set for HDR tone mapping (the SIMD-optimized tonemapx / libplacebo filters) on FreeBSD. `latest` / `8` is the 8.x line (`jellyfin-ffmpeg8`); `7` is the 7.x line (`jellyfin-ffmpeg7`). In every tag `ffmpeg` / `ffprobe` point at that line's binaries. Standalone CLI image, not a service. |
| [Nextcloud](https://github.com/daemonless/nextcloud) | Online collaboration platform providing groupware capabilities by default, extensible with additional apps. |
| [OpenCloud-Radicale](https://github.com/daemonless/opencloud-radicale) | A simple CalDAV (calendar) and CardDAV (contact) server. |
| [OpenSpeedTest](https://github.com/daemonless/openspeedtest) | Self-hosted HTML5 Network Speed Test on FreeBSD. |
| [Organizr](https://github.com/daemonless/organizr) | HTPC/Homelab Services Organizer on FreeBSD. |
| [Paperless-ngx](https://github.com/daemonless/paperless-ngx) | A community-supported open-source document management system that transforms your physical documents into a searchable online archive so you can keep, well, less paper. |
| [SmokePing](https://github.com/daemonless/smokeping) | Network latency monitor with historical graphing — tracks round-trip times and packet loss to your hosts over time. |
| [Stirling-PDF](https://github.com/daemonless/stirling-pdf) | Locally hosted web application for performing various operations on PDF files — merge, split, compress, convert, OCR, and more. |
| [Thelounge](https://github.com/daemonless/thelounge) | The self-hosted web IRC client on FreeBSD. |
| [UniFi Network](https://github.com/daemonless/unifi) | Ubiquiti UniFi Network Application for managing UniFi access points, switches, and gateways. |
| [Vaultwarden](https://github.com/daemonless/vaultwarden) | Lightweight Bitwarden-compatible password manager server — self-host your passwords, secrets, and secure notes. |
| [Versitygw](https://github.com/daemonless/versitygw) | Versitygw on FreeBSD. |
| [k9s](https://github.com/daemonless/k9s) | k9s, the Kubernetes terminal UI, with kubectl, on FreeBSD. Mount your kubeconfig and run it interactively. |
| [n8n](https://github.com/daemonless/n8n) | Fair-code workflow automation platform with native AI capabilities — combine visual building with custom code and 400+ integrations. |
| [ntfy](https://github.com/daemonless/ntfy) | Simple HTTP-based pub-sub notification service: send notifications to your phone or desktop from any script with a PUT or POST. |



## Quick Links

- [Documentation](https://daemonless.io)
- [Quick Start Guide](https://daemonless.io/guides/quick-start/)
- [Image Catalog](https://daemonless.io/images/)
- [Build & Version Status](https://daemonless.io/status/)
- [fjord Web UI](https://fjord.daemonless.io)
- [Contributing Guide](CONTRIBUTING.md)
- [Discord Community](https://discord.gg/Kb9tkhecZT)

## Getting Started

With [fjord](https://fjord.daemonless.io):

```sh
fjord install radarr
```

With Podman (`ocijail`):

```sh
# Pull an image
podman pull ghcr.io/daemonless/radarr:latest

# Run with PUID/PGID mapping
podman run -d --name radarr \
  -p 7878:7878 \
  --annotation org.freebsd.jail.allow.mlock=true \
  -e PUID=1000 -e PGID=1000 -e TZ=UTC \
  -v /containers/radarr:/config \
  -v /path/to/movies:/movies \
  -v /path/to/downloads:/downloads \
  ghcr.io/daemonless/radarr:latest
```

## License

BSD-2-Clause