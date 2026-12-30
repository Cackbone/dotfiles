function nee --description 'Emacs in IDE mode: the file or folder, treemacs and Claude Code'
    set -l target (path resolve -- (test (count $argv) -gt 0; and echo $argv[1]; or echo .))
    set target (string replace -a '\\' '\\\\' -- $target | string replace -a '"' '\\"')
    emacsclient -nc -a "" -F '((fullscreen . maximized))' -e "(my/ide \"$target\")" >/dev/null &
end
