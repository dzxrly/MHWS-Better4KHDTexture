<h1 align="center">Graphics Enhancement</h1>

<p align="center">A PC graphics mod for <strong>Monster Hunter Wilds</strong></p>

<p align="center">
  <a href="https://github.com/dzxrly/MHWS-Better4KHDTexture/releases/latest"><img src="https://img.shields.io/github/v/release/dzxrly/MHWS-Better4KHDTexture?filter=v%2A&amp;style=flat-square&amp;logo=github" alt="Latest release"></a>
  <a href="https://www.nexusmods.com/monsterhunterwilds/mods/5364"><img src="https://img.shields.io/badge/Nexus%20Mods-Graphics%20Enhancement-F97316?style=flat-square" alt="Graphics Enhancement on Nexus Mods"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/dzxrly/MHWS-Better4KHDTexture?style=flat-square" alt="MIT License"></a>
</p>

<p align="center"><strong>English</strong> · <a href="docs/README.zh-Hans.md">简体中文</a> · <a href="docs/README.zh-Hant.md">繁體中文</a></p>

<p align="center">
  <a href="https://github.com/dzxrly/PyREUser3">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/dzxrly/PyREUser3/branding/powered-by-pyreuser3-simple-dark.svg">
      <img alt="Powered by PyREUser3" src="https://raw.githubusercontent.com/dzxrly/PyREUser3/branding/powered-by-pyreuser3-simple-light.svg">
    </picture>
  </a>
</p>

<p align="center"><strong><a href="https://github.com/dzxrly/MHWS-Better4KHDTexture/releases/latest">Download the latest version</a></strong></p>

## What it changes

- Increases texture and mesh streaming budgets, softens small-object culling, extends grass visibility, and disables moss distance culling.
- Forces highest-tier PC and menu mappings for shadows, vegetation, fur, wind simulation (including Off), ground, water effects, ambient light, ambient occlusion, sky/clouds, contact shadows, global illumination, and sand, snow, and water detail. Sets texture filtering to 16× anisotropic, disables Variable Rate Shading, maps Low Bloom to High (keeping Off), and raises most overall preset items to Ultra except anti-aliasing, depth of field, and volumetric fog quality.
- **Ray tracing stays requested at High even if you select Off in the menu**, keeping all PC presets unified.
- Turns off fog, volumetric fog, film grain, lens flare, god rays, and lens distortion in PC presets. Upscaling, Native AA, and other post-processing behavior stay unchanged. Individual scenes can still apply their own effects.

These forced mappings, higher budgets, and always-on ray tracing requests can add GPU and VRAM load. Some menu choices ignore lower or Off selections, while individually saved screen space reflections and subsurface scattering can still override the overall preset. The highest texture tier uses the game's High Resolution Texture Pack when installed.

## Installation

1. Download `GraphicsEnhancement_<version>.zip` from the latest mod release.
2. Extract the archive and copy its `natives` folder into the game directory, next to `MonsterHunterWilds.exe`.
3. Launch the game, expand **LooseFileLoader** in the REFramework menu, and check **Enable Loose File Loader**. Restart the game if you enabled it after the game had already loaded.

If you are upgrading from a previous version, replace the files supplied by this mod. Reapply your graphics settings in the game menu so the updated option mappings are used.

## Uninstallation

Close the game and remove the files you copied from the mod archive. If you manage the mod through a mod manager, disable it there.
