# Android 15 vs Android 16 CDD 主要差異摘要

> 此文件為 Tech Manager 等級的分析，重點標示 Android 16 對設備製造商的新增/變更要求。

---

## 🔴 新增需求 (New Requirements Added in Android 16)

### 1. Handheld (手機) 相關

#### 1.1 Vulkan 1.1 強制要求
- **[7.1.4.2/H-2-1]** 64-bit 設備 (非 low RAM) **必須支援 Vulkan 1.1**
  - 適用條件：declare 64-bit ABI 且 `ActivityManager.isLowRamDevice()` 回傳 false

#### 1.2 Live Update Notification 新框架
針對 API level 36.1+，引入全新的 **Promoted Live Update Notification** 系統：
- **[3.8.3.1/H-0-1]** MUST 在 lockscreen 顯眼位置顯示
- **[3.8.3.1/H-0-2]** MUST 以展開狀態顯示
- **[3.8.3.1/H-0-3]** MUST NOT 提供收合按鈕
- **[3.8.3.1/H-0-4 ~ H-0-13]** 詳細規範 notification 樣式、Status Chip、文字格式等

### 2. Automotive (車機) 相關 ⚠️ 大量新增

#### 2.1 GPU 相關
- **[7.1.1.1/A-0-3]** MUST 支援 GPU composition 至少與最高解析度內建螢幕相同
- **[7.1.4.2/A-1-1]** 若支援 Vulkan，MUST 滿足 Android Baseline 2021 profile
- **[7.1.4.5/A-1-1]** HDR 螢幕需支援特定 EGL/VK 擴展
- **[7.1.4.6/A-0-1]** MUST 回報 GPU profiling 能力
- **[7.1.4.6/A-1-1~A-1-4]** GPU profiling 詳細 schema 需求 (counters, RenderStages, frequency)

#### 2.2 App Compatibility
- **[7.1.5/A-0-1]** MUST 支援 legacy app compatibility mode

#### 2.3 USB 相關
- **[7.7.1/A-1-1]** USB peripheral mode MUST 實作 AOA API
- **[7.7.2/A-1-1]** USB host mode MUST 實作 USB audio class
- **[7.8.2.2/A-1-1~A-1-4]** USB audio device type 回報要求

#### 2.4 Performance 基準線
- **[8.1/A-0-1~A-0-3]** Frame latency、UI latency、Task switching 時間限制
- **[8.2/A-0-2~A-0-5]** 儲存讀寫最低效能要求：
  - Sequential write: ≥5 MB/s
  - Random write: ≥0.5 MB/s
  - Sequential read: ≥15 MB/s
  - Random read: ≥3.5 MB/s

#### 2.5 MPC (Media Performance Class) for Automotive
若 Automotive 宣告 MPC ≥ U：
- **[8.2/A-1-1~A-1-5]** 更高效能要求 (150/10/250/100 MB/s)

#### 2.6 隱私/安全
- **[9.8/A-1-1~A-1-5]** VisualQueryDetectionService 相關限制

#### 2.7 Intent Handler
- **[3.2.3.1/A-0-2]** MUST 處理 `ACTION_GET_CONTENT`, `ACTION_OPEN_DOCUMENT`, `ACTION_OPEN_DOCUMENT_TREE`, `ACTION_CREATE_DOCUMENT`
- **[3.2.3.1/A-1-1]** Settings embed deep link 支援

#### 2.8 Telecom
- **[7.4.1.2/A-1-1~A-1-2]** 若支援通話，MUST declare `android.software.telecom` 並實作 telecom framework

---

## 🟡 變更需求 (Changed/Updated Requirements)

### 1. API Level 變更
- **[C-0-8]** 最低 target API level: 23 → **24**

### 2. WebView User Agent (3.4.1/C-1-3)
- 針對 SDK level 35 及以下 app，維持既有格式
- 移除 C-1-5 需求

### 3. Multi-Window (3.8.14)
- **移除** [C-1-2] `android:resizeableActivity` 強制遵守要求

### 4. Device Policy Management (3.9.1.2, 3.9.4, 3.9.5)
- 簡化條件：原本 `android.software.device_admin` **OR** `android.software.managed_users`
- 改為僅需 `android.software.device_admin`

### 5. Contacts Custom Local Account (3.18)
- **Custom local account** 定義更新：ACCOUNT_NAME 和 ACCOUNT_TYPE 都需非 null

### 6. Audio Latency (5.6)
- RTL 要求：250ms → **200ms**
- MAD 要求：30ms → **25ms**

### 7. Audio Codec (5.1.3)
- 新增 **G.711 μ-law 和 A-law** 支援 (8 kHz, mono/stereo/5.1, WAV)

### 8. Audio Offload (5.5.4)
- **[C-SR-2]** STRONGLY RECOMMENDED 實作 AAC, MP3, OPUS, PCM offload playback

---

## 🟢 移除需求 (Removed Requirements)

### 1. Handheld Telephony (移除 2.2.5/H-1-1)
```
If device implementations declare support for `android.hardware.telephony`, they:
  * [9.5/H-1-1] MUST NOT set `UserManager.isHeadlessSystemUserMode` to `true`.
```
此要求已移除。

### 2. Handheld Headless System User (移除 9.5/H-4-1, H-4-2)
```
If Handheld device implementations set `UserManager.isHeadlessSystemUserMode` to `true`, they:
  * [9.5/H-4-1] MUST NOT include support for eUICCs, nor for eSIMs with calling capability.
  * [9.5/H-4-2] MUST NOT declare support for `android.hardware.telephony`.
```
此限制已移除。

### 3. Multi-Window resizeableActivity (3.8.14/C-1-2)
- 原本強制遵守 `android:resizeableActivity` 屬性，現已移除

### 4. TV Input Framework (Section 3.12)
- 從 Section 3.12 移至 Television 專屬 section
- Section 3.12 標記為 "N/A"

### 5. Tablet USB AOA (7.7.1/Tab)
- 移除 Tablet 可選實作 AOA 的相關條目

---

## 📊 重點影響評估

| 領域 | 影響程度 | 主要變更 |
|------|---------|---------|
| **Handheld/Phone** | 🟡 中等 | Vulkan 1.1 強制、Live Update Notification |
| **Automotive** | 🔴 高 | 大量新增 GPU/Performance/USB 要求 |
| **TV** | 🟢 低 | 架構調整，無新增功能要求 |
| **Tablet** | 🟢 低 | 移除部分可選項 |
| **Audio** | 🟡 中等 | Latency 要求收緊、新 codec 支援 |
| **Security** | 🟡 中等 | Device Policy 簡化 |

---

## ✅ 建議行動項目

### For Handheld Teams:
1. 確認 64-bit 設備是否已支援 Vulkan 1.1
2. 更新 Notification 系統以支援 Live Update Notification
3. 確認 audio latency 是否符合新標準 (RTL ≤ 200ms)

### For Automotive Teams:
1. **Priority 1**: 儲存效能測試 (新增強制基準線)
2. **Priority 2**: GPU profiling 功能實作
3. **Priority 3**: USB audio/AOA 支援確認
4. **Priority 4**: Intent handler 完整性檢查

### For Platform Teams:
1. Target API Level 提升至 24+
2. Device Policy 相關 code path review
3. Audio offload 實作規劃

---

*Generated: 2026-01-19*
*Source: Android 15 vs 16 CDD Diff Analysis*
