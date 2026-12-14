# 4PlayersCoop for GTA VI

Experience GTA VI Story Mode with up to three friends through shared-screen cooperative gameplay. Play locally on the same PC or remotely using input-streaming tools, without dedicated multiplayer servers.

**4PlayersCoop v1.1.0 for [vodka](https://github.com/skuza-oss/vodka) (`main`).** Choose the matching version on [GitHub Releases](https://github.com/vyksav/4PlayersCoop/releases) before installing.

[Installation](#clean-installation) · [Upgrade](#upgrading-from-v100) · [Full controls](CONTROLS.md) · [Changelog](CHANGELOG.md) · [Support](#support-and-bug-reports)

![Shared-screen co-op in GTA VI Story Mode](docs/GTAVI-Coop-Image1.jpg)

[More gameplay](docs/GTAVI-Coop-Image2.jpg) · [v1.1.0 Mod Menu](docs/GTAVI-Coop-Image3.jpg) · [v1.0.0 gameplay demo on YouTube](https://www.youtube.com/watch?v=LuQS2LR_EJQ)

Version 1.1.0 adds configurable Friendly Fire, improves the Mod Menu layout and fixes device assignment issues. See the [changelog](CHANGELOG.md) for details.

## Features

- Local co-op for 2, 3 or 4 players.
- Automatic dynamic shared camera.
- Individual keyboard and controller assignments.
- Independent combat and target selection.
- Cooperative driving and passenger combat.
- Customizable player health bars.
- Ammunition display and optional infinite ammunition.
- Configurable Friendly Fire.
- Manual and automatic teammate revival.
- Individual loadouts and shared pickups.
- Character appearance customization.
- In-game co-op menu with controller support.

## Requirements and compatibility

| Component | What you need |
| --- | --- |
| Platform | Windows x64 with a working **vodka** installation and its runtime prerequisites |
| Game | Your own GTA VI Xbox Series build `1.0.2.1` with `game_scarlett_master.exe` (PE timestamp `1794606036`) |
| Stable track | **vodka (`main`)** is the base. |
| Input | One device per simultaneous player. Keyboard and mouse count as one device. See [controller mappings](CONTROLS.md). |

Experimental AMD support is available through a separate build based on LARP-AMD 4.6. Compatibility, performance and stability may vary across GPU models.

Keep AMD testing in a separate installation and follow that build's own instructions. Never mix its files with the stable package.

Co-op runs in offline Story Mode. Everyone shares one view. Remote desktop tools such as Parsec can stream the host's session and forward inputs. Assign each guest only their own device. The mod has no built-in network multiplayer or split-screen.

## Clean installation

1. Set up **vodka** in a fresh folder. Run its `configure.cmd` and confirm that `game-dir.txt` points to the folder containing the game executable. Check that Story Mode starts, then close it.
2. Build or download `4PlayersCoop-v1.1.0-Windows-x64.zip` and `SHA256SUMS.txt`. In PowerShell, run `Get-FileHash .\4PlayersCoop-v1.1.0-Windows-x64.zip -Algorithm SHA256` and compare the result with the ZIP's entry. Stop if they differ.
3. Extract the **entire Windows ZIP** into your **vodka** folder. You should see `Play-Coop.cmd`, `PROVENANCE.json` and the ZIP's own `SHA256SUMS.txt` beside `game-dir.txt`. Keep the downloaded outer checksum file elsewhere.
4. Run **Play-Coop.cmd**. Once you can move in Story Mode, press **F8** and select **P2 → Create P2**.

The launcher checks the packaged host (`bin/larp-coop.exe`), core (`runtime/shvi/shvi_core.dll`) and plugin (`runtime/shvi/plugins/story_probe.asi`) against both internal records. If a component fails verification, re-extract the complete matching ZIP. The package already places each file where it belongs.

## Upgrading from v1.0.0

1. Close the game and launcher. Back up the entire old installation outside the destination. Include all of `profile/` (saves and device assignments in `profile/data/`, including `coop-input.cfg` if present), `runtime/shvi/coop.ini` and the LarpCity files `controls.ini`, `options.ini`, `game-dir.txt`, `cache/` and `data/`. Back up any custom save or cache locations too.
2. Follow clean installation steps 1 through 3 in a fresh LarpCity 1.2.4 folder. Before starting co-op, copy the old `profile/` beside the new `Play-Coop.cmd`. Restore `controls.ini`, `options.ini` and `game-dir.txt` beside it and verify the game path. If the old setup had a nested `LarpCity/`, take these files and the cache from there. Keep standalone LARP data separate from the co-op profile. If you used a custom save location, copy the active save tree into `profile/data/` preserving its layout.
3. To reuse shader precompilation on a compatible setup, copy the entire saved cache into the new `cache/` beside `Play-Coop.cmd`, including `shaders/` and `pipelines/`. Avoid mixing caches. Compatibility across LARP versions is not guaranteed. If unsure or if loading fails, close the game, move the restored cache aside and let LARP rebuild it.
4. Compare your old `coop.ini` with the new one. Transfer supported preferences into the new file, keeping new keys and defaults. Avoid duplicate keys. Leave the new launcher, binaries, manifests and remaining runtime files intact.
5. Start `Play-Coop.cmd`, load a familiar save and check controls, device assignments and menu preferences. Keep the backup until you have verified your progress.

## Mod Menu and configuration

P1 controls the protagonist. Each friend controls a separate character (a **clone**) in slots P2–P4. Use **Testing** to try multiple characters with one device.

Open **F8 → P1 → Device** to choose your input. Create each teammate from their own page, then choose **Device** there. If a device is reserved, change its current owner's assignment first. **Reunite team** brings teammates back to P1.

**Dynamic camera** starts with the first clone and restores the original view when the last one is removed. You can override it during the session or enable it solo. Under **Weapons & pickups**, choose individual or team pickups. Use a player's **Weapon** page for a specific loadout.

Create players from the menu even if your configuration mentions automatic spawning. The current plugin ignores the legacy `clones` setting.

The menu saves these preferences to `runtime/shvi/coop.ini`. Close the game before editing by hand.

| Menu option | Default | Effect |
| --- | --- | --- |
| Health Bars | `health_bars = both` | Choose `hud`, `overhead`, `both` or `off`. Tags remain when bars are off. |
| Ammo Display | `ammo_display = on` | Show total ammo and reload status independently of health bars. |
| Friendly Fire | `friendly_fire = off` | Enable teammate damage and co-op targeting with `on`. |
| Infinite Ammo | `infinite_ammo = off` | Give P2–P4 unlimited reserve with normal reloads using `on`. |
| P2-P4 Revive | `clone_revive = manual` | Choose **Revive** on the downed player's page or set `auto` for a five-second delay. |

## Controls at a glance

| Action | Keyboard and mouse | Xbox / PlayStation |
| --- | --- | --- |
| Toggle menu | F8 | RB / R1 + D-pad Left, or click both sticks |
| Select / back | Enter / Backspace | A / B or Cross / Circle |
| Move | W A S D | Left stick |
| Aim / fire | Right / left mouse button | LT / RT or L2 / R2 |
| Switch targets while aiming | Q / E | Flick right stick |
| Enter or exit a vehicle | F | Y / Triangle |

See the **[full controls guide](CONTROLS.md)** for P1 camera modes, P2–P4 mappings, driving, Testing and fallback shortcuts.

## Known Issues & Limitations

**Current limits**

- P2–P4 have a smaller action set than the native protagonist. Police response and wanted levels have no dedicated shared co-op system. Do not expect equivalent behavior for each player.
- Ammo Display shows the total for the equipped ammo type. A reliable magazine/reserve split is unavailable. The count stays hidden when the game cannot supply it.
- **Story Characters** depends on story progress and may show missing textures. **Appearance borrowing** is experimental and can affect vehicle and NPC behavior. Keep the default Jason model for the most predictable experience.
- AMD support remains experimental. Only LARP 1.2.4 is the stable baseline.

**Reports under investigation**

- Intermittent graphical issues have been reported, including a white strip along the bottom of the screen.
- Reports of problems during protagonist transitions have not been reproduced consistently. No cause has been confirmed for either report.

## Development Roadmap

| Feature | Status |
|---|---|
| AMD GPU Support | Experimental |
| Migration from LARP to Vodka | Planned |
| Split-screen Support | Planned |
| Online Multiplayer | Planned |
| Expanded Character Customization | Planned |
| Co-op Police & Wanted System | Under Research |
| Performance & Stability Improvements | Ongoing |
| Dedicated Co-op Launcher | Under Consideration |

Plans depend on technical feasibility and community feedback. There are no promised dates.

## Support and bug reports

Use [GitHub Issues](https://github.com/vyksav/4PlayersCoop/issues) for technical support and bug reports. Include the mod version and track, LARP and game builds, GPU and driver, player count, device assignments, steps to reproduce, expected and actual results, and how often it happens. For transition issues, include the starting and ending protagonists and story context.

Attach relevant excerpts from `profile/logs/play.log`, `runtime/shvi/shvi.log` and, if available, `crashes.log`. Remove personal paths and identifiers first.

Follow [@vyksav on X](https://x.com/vyksav) for updates. Get compiled downloads and matching source from [GitHub Releases](https://github.com/vyksav/4PlayersCoop/releases).

## Credits and licenses

Created by [@vyksav](https://x.com/vyksav) with contributions from the community. Thanks to the LarpCity / LARP, CNF LARP, VIctory and ScriptHook VI contributors.

Project code is licensed under [GPL-3.0-or-later](LICENSE). See [third-party notices and credits](THIRD_PARTY_NOTICES.md) for upstream licenses, including NativeDB attribution. See [BUILD.md](BUILD.md) for Corresponding Source and [CONTRIBUTING.md](CONTRIBUTING.md) to contribute.

This independent project contains no proprietary game files and is not affiliated with or endorsed by Rockstar Games or Take-Two Interactive.
