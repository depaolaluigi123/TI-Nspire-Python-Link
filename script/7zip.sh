#!/bin/bash
# Gets the official 7-Zip for this system, used to compress the archives with
# Ultra compression, and prints the path of its program. It is kept in
# build/7zip/<system>, so later builds reuse it without downloading it again.
#   Linux (x86_64): 7zz, a static program that also runs in the build containers
#   macOS:          7zz, universal (Apple Silicon and Intel)
#   Windows:        7zr.exe, the standalone 7-Zip that writes .7z archives
set -euo pipefail
version=26.06
base="https://github.com/ip7z/7zip/releases/download/$version"
case "$(uname -s)" in
    Linux)
        os=linux program=7zz file="7z${version//./}-linux-x64.tar.xz"
        sha=2b539cf067b2ad48e1baa5093dbaa8818b73542d1222a0ffde9dc5f2922ea62e ;;
    Darwin)
        os=macos program=7zz file="7z${version//./}-mac.tar.xz"
        sha=b6f17920b4240940461dac8ef4009891881ac44d2a5ead625ede2ec8472185dd ;;
    MINGW*|MSYS*|CYGWIN*)
        os=windows program=7zr.exe file=7zr.exe
        sha=e80db2dad715a6c5adabe292d31ed54e11f4e9b99ca349827b50573b175891bc ;;
    *)
        echo "7-Zip: unsupported system $(uname -s)." >&2
        exit 1 ;;
esac
dir="$(cd "$(dirname "$0")/.." && pwd)/build/7zip/$os"
if [[ ! -x "$dir/$program" || ! -f "$dir/.installed-$version" ]]; then
    mkdir -p "$dir"
    curl --fail --location --retry 2 --silent --show-error --output "$dir/$file.partial" "$base/$file"
    mv "$dir/$file.partial" "$dir/$file"
    echo "$sha  $dir/$file" | sha256sum -c - >&2
    rm -f "$dir"/.installed-*
    case "$file" in
        *.tar.xz)
            rm -f "$dir/$program"
            if [[ "$os" == linux ]]; then
                tar xJf "$dir/$file" -C "$dir" 7zzs
                mv "$dir/7zzs" "$dir/$program"
            else
                tar xJf "$dir/$file" -C "$dir" "$program"
            fi
            rm -f "$dir/$file" ;;
    esac
    chmod 755 "$dir/$program"
    touch "$dir/.installed-$version"
fi
echo "$dir/$program"
