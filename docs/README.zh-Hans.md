<h1 align="center">图形效果增强</h1>

<p align="center">面向 PC 版<strong>《怪物猎人：荒野》</strong>的画质 MOD</p>

<p align="center">
  <a href="https://github.com/dzxrly/MHWS-Better4KHDTexture/releases/latest"><img src="https://img.shields.io/github/v/release/dzxrly/MHWS-Better4KHDTexture?filter=v%2A&amp;style=flat-square&amp;logo=github" alt="Latest release"></a>
  <a href="https://www.nexusmods.com/monsterhunterwilds/mods/5364"><img src="https://img.shields.io/badge/Nexus%20Mods-Graphics%20Enhancement-F97316?style=flat-square" alt="Graphics Enhancement on Nexus Mods"></a>
  <a href="../LICENSE"><img src="https://img.shields.io/github/license/dzxrly/MHWS-Better4KHDTexture?style=flat-square" alt="MIT License"></a>
</p>

<p align="center"><a href="../README.md">English</a> · <strong>简体中文</strong> · <a href="README.zh-Hant.md">繁體中文</a></p>

<p align="center">
  <a href="https://github.com/dzxrly/PyREUser3">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/dzxrly/PyREUser3/branding/powered-by-pyreuser3-simple-dark.svg">
      <img alt="Powered by PyREUser3" src="https://raw.githubusercontent.com/dzxrly/PyREUser3/branding/powered-by-pyreuser3-simple-light.svg">
    </picture>
  </a>
</p>

<p align="center"><strong><a href="https://github.com/dzxrly/MHWS-Better4KHDTexture/releases/latest">下载最新版</a></strong></p>

## 画质改动

- 提高纹理和模型的流送预算，减轻小物体过早消失，延长草地可见距离并关闭苔藓距离剔除。
- 将 PC 预设与菜单中的阴影、植被、毛发、风场（含关闭）、地表、水体流动、环境光、环境光遮蔽、天空/云、接触阴影、全局光照，以及沙地、积雪和水面细节强制映射到最高档。纹理过滤采用 16× 各向异性，关闭可变速率着色，Bloom 低档映射到高档（保留关闭），总体预设除抗锯齿、景深和体积雾质量外统一为极高档。
- **即使在菜单中选择关闭，光追仍会请求启用高档**，以保持所有 PC 预设一致。
- PC 预设关闭普通雾、体积雾、胶片颗粒、镜头光晕、光束和镜头畸变。超分、Native AA 及其他后处理行为不变，个别场景可另行应用效果。

更大的流送预算、强制映射和始终请求高档光追可能增加 GPU 和显存开销。部分菜单即使选低或关闭也会被映射为高档，而单独保存的屏幕空间反射和次表面散射仍可能覆盖总体预设。安装游戏的高分辨率纹理包后，最高纹理档可使用其中的纹理资源。

## 安装

1. 从 MOD 最新发布页下载 `GraphicsEnhancement_<version>.zip`。
2. 解压后，将其中的 `natives` 文件夹复制到游戏根目录，与 `MonsterHunterWilds.exe` 同级。
3. 启动游戏，在 REFramework 菜单中展开 **LooseFileLoader**，勾选 **Enable Loose File Loader**。如果游戏加载完成后才打开该选项，请重启游戏。

从旧版升级时，覆盖本 MOD 提供的文件即可。安装后可在游戏菜单重新应用一次画质设置，让新版选项映射生效。

## 卸载

退出游戏，删除当初从压缩包复制进去的文件。通过 MOD 管理器安装的用户可以直接在管理器里停用本 MOD。
