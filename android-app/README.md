# 雅思备考工作台 · Android 版

基于 `ielts-study/hub/` 的 10 个页面生成，零外部依赖、离线可用。

## 两种使用方式

### A. PWA（最省事，需发布到 HTTPS）

`www/` 是完整 PWA：manifest + Service Worker + 桌面图标 + 离线缓存。

发布后用手机 Chrome 打开链接 → 菜单 → 「安装应用 / 添加到主屏幕」→ 桌面出现「雅思备考」图标，点开即全屏 App，断网也能用。

### B. Android Studio 工程（自己打包 APK）

`android/` 是完整 Android 工程，WebView 直接加载 `assets/www/index.html`，无需联网。

1. Android Studio 打开 `android/` 目录。
2. 等待 Gradle 同步（首次需下载 Gradle 8.7 与 Android SDK 35）。
3. 连接手机（USB 调试）→ 点 Run，或 Build → Generate Signed Bundle / APK 生成安装包。
4. 最低 Android 6.0（API 23）。朗读功能依赖系统 Google 文字转语音引擎。

## 目录

- `www/` — PWA 站点（9 面板 + 顶导/底导 + 离线缓存）
- `android/` — Android Studio 工程（assets 内已打包同一份页面）
- `ielts-study-android.zip` — 两份内容的打包，方便传输

## 数据说明

学习进度保存在本机 WebView / 浏览器的 localStorage，不跨设备同步。PWA 版本更新需升级 `sw.js` 里的 `CACHE` 版本号；Android 工程更新需替换 `app/src/main/assets/www/` 并重新打包。
