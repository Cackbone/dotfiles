# dotfiles — synthwave rice

Arch Linux · **[AlephWM](https://github.com/Cackbone/alephwm)** (my own Wayland compositor: every screen is an infinite, zoomable canvas) · waybar · kitty · rofi · mako · hyprlock
AlephWM is the default session. **niri** (scrollable tiling) and the
old **i3 / polybar / picom** session stay as fallbacks: pick one at the LightDM login screen.

![The rice: fastfetch, the now-playing player, Claude usage, the key cheat sheet, btop and yazi](screenshots/rice.png)

*The big screen: the showcase scene (`Mod+F8`) — fastfetch, now playing, Claude usage, the key cheat sheet, btop and yazi over the night-city wallpaper.*

## Install

```sh
git clone --recursive git@github.com:Cackbone/dotfiles.git
cd dotfiles
./install.sh --packages   # pacman -S packages.txt, then stow everything
```

Every directory at the top level is a [GNU Stow](https://www.gnu.org/software/stow/) package that mirrors `$HOME`
(`niri/.config/niri/config.kdl` → `~/.config/niri/config.kdl`). Files in `~/.config` are symlinks into this repo,
so editing the live config *is* editing the repo; `git status` shows what changed.

| Package | What |
|---|---|
| `alephwm` | the default session: [AlephWM](https://github.com/Cackbone/alephwm), built from source (in its repo: `cargo install --locked --path crates/alephwm`, then `sudo resources/install.sh` for the login entry). Each screen has its own desktops 1–5, each an infinite canvas; same keys as niri. `config.toml`: keys, screens, autostart, window rules (`alephwm --check-config`; `Mod+Shift+C` reloads). `scenes/showcase.toml`: the showcase as a scene — `Mod+F8` opens it on the big screen, `Mod+Shift+F8` saves the current layout into it; it opens at login when that screen is connected, closes when it's unplugged and comes back with it. `showcase-panes.py`: its clock and key cheat sheet panes. `[nested]`: when AlephWM is started from another session, it runs in a window there with the three screens side by side (for trying changes) |
| `niri` | compositor, keybinds (AZERTY, same jklm as i3), outputs, window rules |
| `waybar` | floating pill bar (`alephwm.jsonc`/`alephwm.css` for AlephWM: its own desktops and window list, the window glyphs as `rewrite` rules, frosted by AlephWM's blur): per-screen desktop and window pills, a music pill (cover, live equalizer — or the icon of the device Spotify plays on — title / artist; click: play/pause, right-click: `nowplaying`, scroll: next/previous), DSEG7 clock; the Arch button is an overview of that screen |
| `kitty` | terminal + `synthwave.conf` palette |
| `fastfetch` | system info with the dithered portrait (kitty image protocol) |
| `fish` | prompt and colors; `fastfetch` sized to the window (redrawn on resize; `fastfetch -w` watch mode keeps the portrait in place and drops lines in short windows); `ne` / `nee` open Emacs (quick window / IDE layout, see `dot-emacs`) |
| `rofi` | launchers/applets (adi1090x); `launchers/type-6/synthwave.rasi` is the one bound to `Mod+D` |
| `mako`, `hyprlock` | notifications, lock screen (`~/.local/bin/lock-screen`, `Mod+Alt+L`, after 10 min idle and before sleep): type the password or just touch the fingerprint reader, after enrolling a finger once with `fprintd-enroll` |
| `wireplumber` | PipeWire session manager limited to video (audio stays on PulseAudio): needed for screen recording / sharing on Wayland (Kooha, OBS, browsers) through `xdg-desktop-portal-wlr` |
| `portal` | `xdg-desktop-portal-wlr` config: pick the screen to record / share by clicking it (themed slurp); `alephwm-portals.conf`: the portals of the AlephWM session; in AlephWM, `xdg-desktop-portal-wlr/alephwm` lets you click a window to share just that window, or empty space for the whole screen (`alephwm/.config/alephwm/share-chooser.sh`) |
| `nowplaying` | `~/.local/bin/nowplaying`: just the current track (cover, title, progress, keys) for spotify_player / Spotify via MPRIS — `Mod+F7`, or right-click the music pill. Also `music-ctl` (playerctl for the bar, nowplaying and media keys: wakes Spotify up when it has dropped an idle session — "no playback found" — and makes sure play/pause really happen, re-sending them when Spotify's rate limiting drops them), `spotify-state` (one shared, rate-friendly playback query for the bar and nowplaying) and `spotify-daemon` (starts spotify_player's daemon at login once the internet is up: started earlier, it can't renew its Spotify login and sits waiting for a browser sign-in) |
| `btop`, `cava` | synthwave themes |
| `gtk` | GTK3/GTK4 synthwave colors on Adwaita-dark (Thunar, pavucontrol, file dialogs); icons: Papirus-Synthwave |
| `yazi` | terminal file manager theme (`Mod+E`) |
| `fonts` | `~/.local/share/fonts`: DSEG7 Classic (seven-segment clock in waybar, SIL OFL, license included) |
| `fontconfig` | JetBrains Mono Nerd Font + Noto Color Emoji fallback |
| `firefox` | `userChrome.css`/`userContent.css` + `user.js`, linked into the default profile by `install.sh`; video decoded by the Intel GPU, AV1 off (see `chromium`) |
| `chromium` | `chromium-flags.conf`: video decoded by the Intel GPU (VA-API), AV1 off so YouTube sends VP9 (the GPU can't decode AV1) |
| `lightdm` | login screen theme (GTK greeter), and AlephWM as the default session once it's installed: **not stowed**, install with `sudo lightdm/install.sh` |
| `boot` | rEFInd boots Arch directly (hold a key for the menu) + Plymouth splash with the portrait: **not stowed**, `sudo boot/install.sh` |
| `claude` | Claude Code theme (`/theme` → Synthwave) and status line (wrapping pills: model, folder, branch, context, 5-hour session; in Emacs only the model, the bars go to the Claude window's mode line). It also saves each session's quotas for `clawd`, and each session's state (working / idle): `~/.local/bin/after-claude` uses it so Claude working counts as activity for the idle lock and screens-off timers (10 / 15 min after the last of your input and Claude's work; closing the lid always locks) |
| `clawd` | `Mod+F9`: Claude plan usage (session, weekly, per-model, credits) with an animated Clawd, awake while a Claude Code session works (hooks in `claude/.claude/hooks/`) |
| `wallpapers` | `~/.local/share/wallpapers`: background, 2× upscale, lock image, portrait |
| `scripts/papirus-synthwave.sh` | builds `~/.local/share/icons/Papirus-Synthwave` (Papirus-Dark + magenta folders), run by `install.sh` |
| `dot-emacs` | submodule: the Emacs config ([camron](https://github.com/Cackbone/camron-theme) theme, treemacs on `F8`, Claude Code on `F9`, `nee` = IDE layout), linked by `install.sh` (`init.el`, `README.org` → `~/.emacs.d/config.org`, `camron-theme.el`) |
| `autostart` | hides nm-applet and picom's XDG autostart entries in the Wayland sessions |
| `i3`, `polybar`, `picom`, `background`, `xfce4` | X11 fallback session |

## Keys (niri)

| Keys | Action |
|---|---|
| `Mod+Tab` / `Mod+O` | overview (zoom out over the canvas) |
| `Mod+J/M`, `Mod+←/→` | focus column left / right |
| `Mod+K/L`, `Mod+↓/↑` | focus window down / up in column |
| `Mod+Shift+…` | move instead of focus |
| `Mod+& é " ' ( - è _ ç` | workspace 1–9 (`+Shift` to send the column) |
| `Mod+R` / `Mod+F` / `Mod+Shift+F` | cycle width / maximize column / fullscreen |
| `Mod+,` / `Mod+;` | pull window into / push out of the neighbouring column |
| `Mod+Z` | tabbed column |
| `Mod+Return` / `Mod+D` / `Mod+V` | kitty / launcher / clipboard history |
| `Mod+E` / `Mod+F3` | yazi / Thunar |
| `Print`, `Mod+F4` | screenshot (region) |
| `Mod+Alt+L` | lock |
| `Mod+Shift+,` | cheat sheet of all binds |

## Keys (AlephWM)

| Keys | Action |
|---|---|
| `Mod+←↓↑→` / `Mod+J K L M` | nearest window in that direction on this screen; at the edge, on to the next screen |
| `Mod+Shift+…` | move the window |
| `Mod+Ctrl+arrows`, `Mod+drag`, drag or two-finger scroll on empty canvas | pan the canvas |
| `Mod+scroll`, `Mod+=` / `Mod+-`, wheel or pinch on empty canvas | zoom |
| `Mod+Tab` / `Mod+O` / `Mod+W` | overview of the current desktop (again to come back); `Mod+Z` / `Mod+à` 100% |
| `Mod+A` | jump home (canvas origin) and back |
| `Mod+& é " ' (` | desktop 1–5 of this screen, each screen has its own (`Mod+²` = previous; `+Shift` sends the window) |
| `Mod+Shift+Ctrl+arrows` | send the window to the next screen |
| `Mod+R` | resize mode like i3: arrows / `j k l m` (40px, `Shift` = 10px), `Esc` to leave |
| `Mod+F` / `Mod+Shift+F` / `Mod+G` | fullscreen / fit to screen / fill free space |
| `Mod+C` / `Mod+T` | centre the window / pin it to the screen |
| `Alt+Tab` | recent windows (keep Alt held and press Tab again to go further back) |
| `Alt+drag` / `Alt+right-drag` | move / resize a window |
| `Mod+Return` / `Mod+D` / `Mod+E` / `Mod+V` | kitty / launcher / yazi / clipboard |
| `Mod+F1` / `Mod+F2` / `Mod+F3` / `Mod+F5` | Firefox / Discord / Thunar / Emacs |
| `Print`, `Mod+F4` / `Ctrl+Print`, `Mod+Shift+F4` / `Shift+Print` | screenshot of a region / the focused window alone (saved to `~/Pictures/Screenshots` and copied) / all screens, copied |
| `Mod+F7` / `Mod+F9` | now playing / Claude usage |
| `Mod+F8` / `Mod+Shift+F8` | showcase on the big screen: open / save the current layout |
| media keys | play/pause, next, previous (`music-ctl`), volume (`pactl`), brightness (`brightnessctl`) |
| `Mod+Alt+L` | lock |
| `Mod+Q`, `Mod+Shift+A` | close window · `Mod+Shift+C` reload the config · `Mod+Shift+E` / `Mod+Ctrl+Shift+Q` quit |

## Not in this repo

- `~/.config/spotify-player/app.toml` (it holds the Spotify app's client ID). Keep
  `playback_refresh_duration_in_ms = 0`: polling Spotify's Web API every few seconds exhausts a
  developer app's quota, and play/pause then gets rejected (HTTP 429) for hours.

## Palette

| | | |
|---|---|---|
| deep `#090d17` | navy `#131244` | panel `#1a1a6e` |
| magenta `#e040fb` | purple `#7b2cbf` | border-dim `#3b2a78` |
| cyan `#00bcd4` | ice `#76e6f2` | lime `#69ff47` |
| red `#ff4f79` | yellow `#ffd166` | text `#e8e6ff` / dim `#8b8bc7` |
