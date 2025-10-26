# ArcGIS Pro Geoprocessing Toolkit

本專案是基於 ArcGIS Pro 3.4 版建立的雙功能地理處理 Web 套件。

---

## 功能一、動態環境報表產生器 (Dynamic Environmental Report Generator, DERG)

### 1.1 概要
DERG 能把 ArcGIS（Pro / Online / Enterprise）分析產出自動轉成一個「可互動網頁報表」，報表包含：地圖（與 ArcGIS Feature Layer 連動）、時間滑桿、關鍵圖表（趨勢 / 統計）、以及自動生成的摘要句（rule-based 或 LLM 草稿）。目標使用者為政府單位、環境監測單位與研究機構。

### 1.2 目標與成功指標
- 在 15 分鐘內，從上傳 dataset 到產出互動報表（含摘要句）。
- 自動摘要的準確率（與人工比對）達 80%（第一版可接受 70% 並迭代）。
- 支援至少一種時序 raster（e.g., NDVI 時序）與一種 vector（e.g., habitat polygons）。

---

## 功能二、時空變化偵測 Dashboard (Spatio-temporal Change Detection Dashboard, SCDD)

### 2.1 概要
SCDD 聚焦在「兩個或多個時間點」或「時序影像」之間的自動化變化偵測。功能包含：影像配準（若需要）、指標（如 NDVI、NDWI、裸土指數）計算、分類變化檢測、變化區高亮視覺化，以及針對每個變化區產生第一句解讀（rule-based）與變化熱點摘要。適合土地利用變遷、植被監測（含紅樹林）與災害影響調查。

### 2.2 目標與成功指標
- 能針對兩個時間點的影像自動生成變化圖，並在 10 分鐘內完成一個中等大小（數百 MB）的區域分析。
- 變化檢測的召回率、精確度需達到預設門檻（依資料而定，第一版以人工核驗為主）。
