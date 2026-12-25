<h1 align="center">圖形效果增強</h1>

<p align="center">適用於 PC 版<strong>《魔物獵人 荒野》</strong>的畫質 MOD</p>

<p align="center">
  <a href="https://github.com/dzxrly/MHWS-Better4KHDTexture/releases/latest"><img src="https://img.shields.io/github/v/release/dzxrly/MHWS-Better4KHDTexture?filter=v%2A&amp;style=flat-square&amp;logo=github" alt="Latest release"></a>
  <a href="https://www.nexusmods.com/monsterhunterwilds/mods/5364"><img src="https://img.shields.io/badge/Nexus%20Mods-Graphics%20Enhancement-F97316?style=flat-square" alt="Graphics Enhancement on Nexus Mods"></a>
  <a href="../LICENSE"><img src="https://img.shields.io/github/license/dzxrly/MHWS-Better4KHDTexture?style=flat-square" alt="MIT License"></a>
</p>

<p align="center"><a href="../README.md">English</a> · <a href="README.zh-Hans.md">简体中文</a> · <strong>繁體中文</strong></p>

<p align="center">
  <a href="https://github.com/dzxrly/PyREUser3">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/dzxrly/PyREUser3/branding/powered-by-pyreuser3-simple-dark.svg">
      <img alt="Powered by PyREUser3" src="https://raw.githubusercontent.com/dzxrly/PyREUser3/branding/powered-by-pyreuser3-simple-light.svg">
    </picture>
  </a>
</p>

<p align="center"><strong><a href="https://github.com/dzxrly/MHWS-Better4KHDTexture/releases/latest">下載最新版</a></strong></p>

## 畫質調整

- 提高材質與模型的串流預算，減少小物件過早消失，拉遠草地可見距離並關閉苔蘚距離剔除。
- 將 PC 預設與選單中的陰影、植被、毛髮、風場（含關閉）、地表、水體流動、環境光、環境光遮蔽、天空／雲層、接觸陰影、全域光照，以及沙地、積雪和水面細節強制對應至最高等級。材質過濾採用 16× 非等向性，關閉可變速率著色，Bloom 低等級對應至高等級（保留關閉），整體預設除抗鋸齒、景深與體積霧品質外統一為極高等級。
- **即使在選單中選擇關閉，光追仍會請求啟用高等級**，以保持所有 PC 預設一致。
- PC 預設關閉一般霧效、體積霧、底片顆粒、鏡頭光暈、光束和鏡頭變形。超解析度、Native AA 及其他後處理行為不變，個別場景可另外套用效果。

較高的串流預算、強制對應與始終請求高等級光追可能增加 GPU 和顯示記憶體開銷。部分選單即使選低或關閉也會被對應為高等級，而單獨儲存的螢幕空間反射與次表面散射仍可能覆蓋整體預設。安裝遊戲的高解析度材質包後，最高材質等級可使用其中的材質資源。

## 安裝

1. 從 MOD 最新發布頁下載 `GraphicsEnhancement_<version>.zip`。
2. 解壓縮後，將其中的 `natives` 資料夾複製到遊戲根目錄，與 `MonsterHunterWilds.exe` 放在同一層。
3. 啟動遊戲，在 REFramework 選單中展開 **LooseFileLoader**，勾選 **Enable Loose File Loader**。如果遊戲已載入才開啟此選項，請重新啟動遊戲。

從舊版更新時，覆蓋本 MOD 提供的檔案即可。安裝後可在遊戲選單重新套用一次畫質設定，讓新版選項對應生效。

## 解除安裝

關閉遊戲，移除先前從壓縮檔複製的檔案。透過 MOD 管理器安裝的使用者可以直接在管理器中停用本 MOD。
