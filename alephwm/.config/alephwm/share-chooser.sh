#!/bin/sh
# Screen sharing in AlephWM (xdg-desktop-portal-wlr's chooser, see
# portal/.config/xdg-desktop-portal-wlr/alephwm): the screens dim, click a window to share
# just that window, or empty space to share the whole screen. Esc cancels.
alephwm msg state |
    jq -r '.state.windows[] | select(.on_screen and .identifier)
        | "\(.on_screen[0] | floor),\(.on_screen[1] | floor) \(.on_screen[2] | floor)x\(.on_screen[3] | floor) window:\(.identifier)"' |
    slurp -r -o -f '%l|%o' -b '#090d1799' -B '#7b2cbf26' -s '#e040fb33' -c '#e040fbff' -w 3 |
    {
        IFS='|' read -r label output # slurp ends without a newline: read still fills them
        case $label in
            window:?*) echo "Window: ${label#window:}" ;;
            *) [ -n "$output" ] && echo "Monitor: $output" ;;
        esac
    }
