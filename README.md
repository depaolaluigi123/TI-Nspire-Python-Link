<details open>
<summary><b>EN English</b></summary>

<p align="center">
  <img src="readme-images/icon.png" width="128" height="128" alt="TI-Nspire Python Link icon">
</p>

<h1 align="center">TI-Nspire Python Link</h1>

<p align="center">
  <b>TI-Nspire Python Link</b> is a free desktop application for managing files on <b>TI-Nspire</b> graphing calculators over USB. It provides a graphical file manager that lets you browse the calculator's storage, transfer files and folders to and from your computer, and inspect device information.
</p>

This project was created because I needed a TI-Nspire file manager that runs on **Linux**.

A further advantage of writing the application in **Python** is that it can run on virtually any operating system (Windows, macOS, Linux, and others) as long as Python 3 and the required dependencies are available.

## Screenshots

<div align="center">

[<img src="readme-images/main-window.png" width="720" alt="Main window: dual-pane file manager, calculator info and screenshot controls">](readme-images/main-window.png)

*Main window: dual-pane file manager, calculator info and screenshot controls.*

[<img src="readme-images/screenshot-live-view.png" width="720" alt="Screenshot preview and live view">](readme-images/screenshot-live-view.png)

*Screenshot preview and live view of the calculator screen.*

[<img src="readme-images/remote-control.png" width="720" alt="Remote control window">](readme-images/remote-control.png)

*Remote control: calculator screen and virtual keypad.*

[<img src="readme-images/options.png" width="720" alt="Screenshot and recording options">](readme-images/options.png)

*Screenshot and recording options.*

---

</div>

## Ways to run the application

You can use TI-Nspire Python Link in four ways. The ready-made apps (1, 2 and 3) need no Python and nothing else to install: Python, the libraries and ffmpeg (for recording) are already inside. Download them from the [Releases page](https://github.com/depaolaluigi123/TI-Nspire-Python-Link/releases).

### 1. Linux: AppImage or archive

Three builds are published: the **standard** one (`TI-Nspire-Python-Link-linux-x86_64.7z` / `.AppImage`) needs glibc 2.30 or newer; the **old_distros** one (`...-old_distros.7z` / `.AppImage`) works on older distributions with glibc 2.28 or newer; the **manylinux2014** one (`...-manylinux2014.7z` / `.AppImage`) goes back to glibc 2.17; the oldest supported releases are CentOS/RHEL 7, Debian 8 and Ubuntu 13.04, and any distribution with glibc 2.17 or newer works. Use the standard build unless the program does not start, then try old_distros and finally manylinux2014.

- **AppImage** (`TI-Nspire-Python-Link-linux-x86_64.AppImage`, or `...-old_distros.AppImage`, or `...-manylinux2014.AppImage`): a single file. Make it executable and start it:
  ```bash
  chmod +x TI-Nspire-Python-Link-linux-x86_64.AppImage
  ./TI-Nspire-Python-Link-linux-x86_64.AppImage
  ```
  It needs FUSE, which desktop distributions normally have (package `fuse3`, or `libfuse2` on older systems). Without FUSE start it with `APPIMAGE_EXTRACT_AND_RUN=1 ./TI-Nspire-Python-Link-linux-x86_64.AppImage`.
- **Archive** (`TI-Nspire-Python-Link-linux-x86_64.7z`): a folder with the same application. Extract it (with 7-Zip; on Debian/Ubuntu `sudo apt install p7zip-full`) and start the program inside it:
  ```bash
  7z x TI-Nspire-Python-Link-linux-x86_64.7z
  ./TI-Nspire-Python-Link/TI-Nspire-Python-Link
  ```
  Keep the whole folder together: the program needs the `_internal` folder next to it. The folder also contains the udev rule file (see [Linux USB Permissions](#linux-usb-permissions)).

Requirements: a 64-bit (x86_64) desktop Linux, with glibc 2.30 or newer for the standard build (for example Ubuntu 20.04 or Debian 11 and later), glibc 2.28 or newer for the old_distros build (for example Debian 10 or RHEL/Rocky 8), or glibc 2.17 or newer for the manylinux2014 build (oldest: CentOS/RHEL 7, Debian 8, Ubuntu 13.04). The only thing to set up is the **udev rule** that lets the user reach the calculator without root: do it once, as described in [Linux USB Permissions](#linux-usb-permissions).

### 2. macOS: app

Download `TI-Nspire-Python-Link-macos.7z`, extract it (with an app that opens `.7z` files, or with 7-Zip: `brew install sevenzip`, then `7zz x TI-Nspire-Python-Link-macos.7z`) and move **TI-Nspire Python Link.app** to Applications. It runs on Intel Macs (macOS 10.14 or later) and on Apple Silicon (macOS 11 or later), and includes everything, ffmpeg too. No USB permissions need to be set up.

The app is not signed with an Apple Developer certificate (it only has a local signature and is not notarized), so macOS blocks it the first time. To open it anyway, do one of these:
- Control-click the app, choose **Open** and confirm;
- on macOS 15 or later: try to open it, then go to **System Settings → Privacy & Security** and choose **Open Anyway**;
- or run `xattr -dr com.apple.quarantine "/Applications/TI-Nspire Python Link.app"` in the Terminal.

If you record with the microphone, macOS asks for permission the first time.

### 3. Windows: app

Download `TI-Nspire-Python-Link-windows-x86_64.7z`, extract it (with [7-Zip](https://www.7-zip.org), or with File Explorer on recent versions of Windows 11) and start `TI-Nspire-Python-Link.exe` inside the `TI-Nspire-Python-Link` folder. Keep the whole folder together: the program needs the `_internal` folder next to it. It runs on 64-bit Windows 10 and 11 and includes everything, ffmpeg too.

The app is not signed, so Windows SmartScreen may warn the first time: choose **More info**, then **Run anyway**.

The only thing to set up, once per computer, is the **WinUSB driver** for the calculator, which libusb needs:
1. connect the calculator and switch it on;
2. download [Zadig](https://zadig.akeo.ie) and start it;
3. choose **Options → List All Devices** and select the calculator ("TI-Nspire" or similar);
4. choose **WinUSB** as the target driver and press **Install Driver** (or **Replace Driver**).

The TI-Nspire software from Texas Instruments uses its own driver: after the change it no longer sees the calculator. To go back, open Device Manager, right-click the calculator, choose **Uninstall device**, tick **Delete the driver software for this device** and replug the calculator.

The Windows app is the newest of the three: if something does not work, please open an issue.

### 4. Any system with Python (Windows, macOS, Linux)

Run the program from the source code with Python, following the guide below (**Requirements**, **Setup**, **Running the Application**). The simplest way to get the program for this is `TI-Nspire-Python-Link-python.7z` on the Releases page (extract it with 7-Zip): it contains only the sources, the launch scripts, the udev rule and a simplified README.

---

## Features

### File management
- **Browse** the calculator filesystem with a path bar, back navigation, and refresh
- **Upload** individual files or entire folders from your computer
- **Download** selected items or folders to your computer
- **Copy**, **move**, **rename**, and **delete** files and directories (copy, move and rename never overwrite an existing item; uploads ask before replacing files). **Copy** and **Move** (also in the right-click menu) put the selected items on a clipboard; open the destination folder and press **Paste** to copy or move them there. The keyboard shortcuts **Ctrl+C**, **Ctrl+X** (move) and **Ctrl+V** work on the file list that has the focus (**Cmd** on macOS); **Delete** or **Backspace** deletes the selected items (with the usual confirmation); in the path box all these keys keep their normal text meaning. Pasting a copy into a folder that already has files with the same names asks what to do: **Cancel**, **Keep both** (the new files get a number, folders are merged) or **Replace** (existing files are overwritten safely; a file and a folder with the same name are never overwritten, the copy is numbered). Items that were deleted or renamed after Copy/Move leave the clipboard by themselves. A copied selection can be pasted several times, in different folders; a moved one only once. Pasting a move into the folder the items come from does nothing but select them. Pasting a copy there asks first: files are copied as `name (1).ext` (then `(2)`, and so on) and folders are merged into themselves recursively. A folder cannot be pasted into itself or its subfolders
- **Create new folders** on the calculator
- **Multi-select operations** for batch work
- **Automatic directory size calculation** in the file list
- **Sorting**: click the **Name**, **Size** or **Modified** heading to sort by that column; click it again to reverse the order. An arrow (▲ ascending, ▼ descending) marks the sorted column. Folders always stay above the files, in both directions; names are compared ignoring upper and lower case, and the folders are reordered as their sizes are calculated
- **Dual mode** (split file system view): in the **File system view** box above the file list, tick **Dual mode** to show two file panes, each with its own folder, path bar and buttons, and choose **Left / Right** or **Top / Bottom**. Drag files or folders from one pane to the other (or onto a folder of the other pane), or copy or move in one pane and paste in the other (the clipboard is shared by the two panes). After every change both panes are updated. Folders, sorting, orientation and dual mode are remembered (the last two between sessions)
- **Modification date** column (see the note below)
- **Backup** of the whole calculator to a `.zip` archive and **restore** from it (buttons in the calculator panel). The restore asks for confirmation, checks the free space first and replaces only the files with the same name, leaving everything else untouched. Both can be interrupted with the Stop button of the progress window: a stopped backup leaves no file on the computer, a stopped restore keeps the files already copied to the calculator (the file in transfer is always finished first). Only `.tns` files are saved: they are the only files the calculator accepts back. System files such as `NspireLogs.zip` are left out and listed at the end

### Drag and drop
When [tkinterdnd2](https://github.com/pmgagne/tkinterdnd2) is installed (included in `requirements.txt`):
- Drop files or folders from your desktop onto the application gui to upload them
- Drag items to move them into another folder
- Drag items outside the application window to download them to your computer

### Device support
- Automatic USB device detection with hot-plug monitoring
- Works with classic TI-Nspire models (Clickpad, Touchpad, CX, CX CAS)
- **CX II / CX II CAS** supported through the additional NNSE USB transport layer (as in libnspire's `cx2.cpp`)
- Displays calculator name, OS version, storage usage, RAM usage and battery status. The calculator only reports a status (OK, low, external power), not a percentage; some models, such as the CX, report nothing

Calculators without a clock (CX, CX CAS) count dates from when they were switched on, so their dates are meaningless and shown as "—".

### Screenshots, live view and recording
- **Screenshot** of the calculator screen, with preview, saved as **JPG** (default, quality 80%) or **PNG**. Quality and compression can be set in **⚙ Options**
- **Copy to clipboard** after each capture (optional). See the note below
- **Quick save** (optional): each capture is saved without questions in a folder and with a name chosen in the options. The folder can be typed or picked with **Browse…**, and both are remembered for the next sessions. If the folder does not exist, the program offers to create it. If the file already exists, you can replace it, keep both (`name (2).jpg`) or cancel
- **Live view** of the calculator screen (about 2–3 frames per second over USB on the CX). File operations keep working during the live view
- **Recording** of the live view to **MP4** or **MKV**, video only by default. The microphone can be recorded too: choose it in the options and lower its volume if needed (from 0 dB down to −40 dB)
- **Remote control** (🎮 button): a window shows the screen in large size next to the keypad of the connected model (TI-Nspire CX / CX CAS, CX II / CX II CAS, Touchpad or Clickpad, chosen automatically and changeable). The keypad has the same keys, labels and colours as the calculator, drawn with simple shapes (not a picture of it); the small labels above the keys (on the keys, on the Clickpad) are their ctrl functions. The keys you click, or type on the computer keyboard, are pressed on the calculator; ctrl + shift turns capitals on (CAPS). Letters, digits, operators, arrows, Enter, Esc, Tab and Backspace work from the keyboard; Ctrl+Enter gives the approximate result. Left-clicking a point of the screen image moves the calculator's touchpad pointer there and clicks (the OK button), e.g. to select a file in the Documents browser. The screen is refreshed 2–3 times per second, so each key shows its effect after a moment. Under the screen there are the same Take Screenshot, Save, Record and Options buttons as in the main window

> **Note on the remote control.** The key presses use a USB service of the calculator that Texas Instruments does not document. Its format comes from [libticalcs](https://github.com/debrouxl/tilibs) (TiLP project). It was tested on a TI-Nspire CX CAS with OS 4.5.3, the only keypad that could be tested: there every key works, including trig and e^x, whose codes were found by trying the free key numbers. No code exists for the scratchpad key, help (ctrl + trig) and capture (ctrl + .): the keypad says so when they are clicked. Switching off (ctrl + on) is never sent. The CX II, Touchpad and Clickpad keypads use the same codes but have not been tested on those calculators.

> **Note on the clipboard.** Images are copied with the Python library [copykitten](https://pypi.org/project/copykitten/), installed with the other dependencies, so no program of the operating system is needed on Windows, macOS or Linux (X11). On Linux the clipboard content normally belongs to the program that copied it and disappears when that program is closed. To avoid this, the copy leaves a small background process that keeps the image available even after TI-Nspire Python Link is closed. The process ends by itself as soon as something else is copied. Only if the library cannot be used (for example in a Wayland session without X11 support), `wl-copy` or `xclip` are used when installed.

The options are saved in `~/.config/ti-nspire-python-link/settings.json` (`%APPDATA%\ti-nspire-python-link` on Windows).

### Robust file operations
The TI-Nspire USB protocol has practical limits on real hardware (for example, native copy commands fail above 32 KiB, and empty directories must be deleted before removing a folder). TI-Nspire Python Link detects these cases and applies transparent fallbacks: read/write for large files, recursive delete and copy built from simpler commands.

The calculator only stores `.tns` files: other files are rejected by the calculator itself (when uploading a folder they are skipped and listed at the end). Its file system is case-insensitive: renaming a file by changing only the letter case is supported. Folders can be nested at most 10 levels deep.

### Languages
- The interface is available in **English** (default) and **Italian**
- Change the language from the **Language** selector in the left panel of the main window

---

## Supported calculators

| Model family | USB Product ID |
|---|---|
| TI-Nspire (Clickpad, Touchpad, CX, CX CAS) | `0xE012` |
| TI-Nspire CX II / CX II CAS | `0xE022` |

All models use Texas Instruments vendor ID `0x0451`.

---

## Requirements

> This section and the next ones up to **Running the Application** describe way 4 (running from source with Python). The ready-made Linux, macOS and Windows apps do not need any of it.

- **Python** 3.7 or newer
- **libusb** (system library for USB access)
- Python packages listed in `requirements.txt`:
  - `pyusb` - USB communication
  - `tkinterdnd2` - drag-and-drop support in the GUI
  - `Pillow` - JPG screenshots (PNG works without it)
  - `copykitten` - copying screenshots to the clipboard
- **tkinter** - install the `python3-tk` system package if it is not already available
- Optional:
  - **ffmpeg** - needed only to record the live view
  - **wl-clipboard** or **xclip** - only for the clipboard on Linux, when copykitten cannot be used (e.g. Wayland without X11 support)

### System packages

**Debian / Ubuntu / Mint**
```bash
sudo apt-get update
sudo apt-get install python3-venv python3-pip python3-tk libusb-1.0-0-dev
# optional: recording
sudo apt-get install ffmpeg
```

---

## Setup

1. **Clone the repository:**
```bash
git clone https://github.com/depaolaluigi123/TI-Nspire-Python-Link.git
```

2. **Create a virtual environment (recommended):**
```bash
python3 -m venv .venv
```

3. **Activate the virtual environment:**
```bash
source .venv/bin/activate
```

4. **Install Python dependencies:**
```bash
pip install -r requirements.txt
```

## Offline dependencies (optional)

You can download the Python packages once and keep them in `offline/libraries/` as local libraries. This lets you create a fresh virtual environment at any time and install **exactly those saved versions**, without contacting PyPI.

This is useful because `pip install -r requirements.txt` may pull **newer releases** over time. The application is tested against specific library versions; an unexpected upgrade can break compatibility. Keeping an offline copy of the versions that work guarantees you can still run the program later, even if upstream packages have changed.

**Download the libraries** (requires internet, once):

```bash
pip download -r requirements.txt -d offline/libraries
```

See [`offline/README-OFFLINE.md`](offline/README-OFFLINE.md) for full maintenance instructions.

**Run with offline install** (creates `.venv` if needed, installs from `offline/libraries/`, then starts the app):

```bash
./launch-offline-libraries.sh
```

The libraries in `offline/libraries/` are not stored in the Git repository (only the folder structure is). After cloning, download them locally or copy them from a backup.

## Linux USB Permissions

On Linux, you need udev rules to access the calculator without root privileges. This applies to every way of running the application (the Linux archive already contains the rule file, `69-ti-nspire-python-link.rules`: copy it to `/etc/udev/rules.d/` and follow steps 3 and 4 below). The file **must** be numbered below `70` (e.g. `69-ti-nspire-python-link.rules`) so it runs before systemd's `70-uaccess.rules`, which grants USB access to the logged-in user for PDA-tagged devices.

1. **Create udev rule file:**
```bash
sudo nano /etc/udev/rules.d/69-ti-nspire-python-link.rules
```

2. **Add the following lines:**
```
# TI-Nspire
SUBSYSTEM=="usb", ATTR{idVendor}=="0451", ATTR{idProduct}=="e012", ENV{ID_PDA}="1"
# TI-Nspire CX II
SUBSYSTEM=="usb", ATTR{idVendor}=="0451", ATTR{idProduct}=="e022", ENV{ID_PDA}="1"
```

3. **Reload udev rules:**
```bash
sudo udevadm control --reload-rules
sudo udevadm trigger
```

4. **Unplug and replug your calculator**

## Running the Application

Run the application:
```bash
python main.py
```

---

## Building the standalone apps

The ready-made apps are created by one script, which works out by itself whether it runs on macOS, Linux or Windows (each app can only be built on its own system). The script only builds the apps; it does not start them:

```bash
./script/build.sh
```

Everything the script downloads is checked against a SHA-256 hash written in the scripts, and the Python packages are installed with `--require-hashes`: a file that is not exactly the expected one is refused. The results are put in `dist/`; the intermediate files go in `build/` and are reused by the next builds. Neither folder is stored in Git. The needed internet access is only for the first build.

On every system the script also always creates `dist/TI-Nspire-Python-Link-python.7z`: the program only (sources, launch scripts, udev rule, a simplified README and the offline libraries guide, in English and Italian), to run with Python and a virtual environment. It is not tied to an operating system; the offline libraries are not included, because they depend on the operating system and the Python version.

### macOS

Build it on a Mac, from a clone of the repository (the version number is taken from the Git tags: tag `v1.0` gives version `1.0`). Install first:
1. the **Xcode Command Line Tools**: `xcode-select --install`
2. **Homebrew** ([brew.sh](https://brew.sh)) and then `brew install tcl-tk@8`. The Tcl/Tk 8.6 headers are needed to compile drag and drop for Apple Silicon; if they are installed elsewhere, set the `TK86_INCLUDE` variable to their folder.

Everything else is downloaded by the script: the Python 3.11 installer from python.org, the sources of FFmpeg, libusb and tkdnd, and the Python packages. It compiles them for Intel and Apple Silicon and merges them into one app. You get:
- `dist/TI-Nspire Python Link.app`: the application
- `dist/TI-Nspire Python Link.7z`: the same app compressed, the file to upload to the Releases page

### Linux

The build runs in **Docker** containers. Three variants are produced:
- `standard`: based on Debian 11, for glibc 2.30 or newer.
- `old_distros`: based on Debian 10, for glibc 2.28 or newer. It is meant for older distributions that the standard build cannot start on, such as Debian 10 and RHEL/Rocky/AlmaLinux 8; it does not go back as far as Debian 9, Ubuntu 18.04 or CentOS 7 (their glibc is older than 2.28).
- `manylinux2014`: based on CentOS 7, for glibc 2.17 or newer. It is the maximum-compatibility build: its oldest supported releases are CentOS/RHEL 7, Debian 8 and Ubuntu 13.04, and anything with glibc 2.17 or newer works. It is the most expensive build: the container has no shared Python, so the build compiles CPython 3.11 from source.

Docker is the only thing to install:
```bash
sudo apt-get install docker.io
sudo usermod -aG docker $USER      # then log out and in again
```
The first build downloads the container images (about 1 GB each) and compiles a small FFmpeg with only what the recorder uses; the next builds reuse it (`build/linux-standard/ffmpeg/`, `build/linux-old_distros/ffmpeg/` and `build/linux-manylinux2014/ffmpeg/`). The manylinux2014 build also compiles a shared CPython once, kept in `build/linux-manylinux2014/python/`. You get, in `dist/`, one folder per variant containing only the archive and the AppImage (the unpacked application stays in `build/`):
- `linux-standard/TI-Nspire-Python-Link-linux-x86_64.7z`
- `linux-standard/TI-Nspire-Python-Link-linux-x86_64.AppImage`
- `linux-old_distros/TI-Nspire-Python-Link-linux-x86_64-old_distros.7z`
- `linux-old_distros/TI-Nspire-Python-Link-linux-x86_64-old_distros.AppImage`
- `linux-manylinux2014/TI-Nspire-Python-Link-linux-x86_64-manylinux2014.7z`
- `linux-manylinux2014/TI-Nspire-Python-Link-linux-x86_64-manylinux2014.AppImage`

**What makes `old_distros` different.** It is the same application, but PyInstaller runs inside Debian 10 instead of Debian 11. Since PyInstaller bundles the non-system libraries found on the build system, the resulting bundle requires glibc 2.28 instead of 2.30 and carries older libraries with it: PulseAudio 12.2, systemd 241, Tcl/Tk 8.6.9 and an FFmpeg compiled against Debian 10. This is exactly what lets it start on older distributions. It works on modern distributions too (glibc is backward compatible), but there the standard build is preferable because it ships newer libraries and fewer known vulnerabilities. The Debian 10 base is end-of-life and receives no security updates, so treat `old_distros` as a compatibility build, not the default one. The AppImage script adapts to the older `mksquashfs` (zstd when available, otherwise gzip, which the AppImage runtime also reads; no `-quiet` if unsupported). FUSE and the udev rule work the same way.

**What makes `manylinux2014` different.** It runs in the official PyPA `manylinux2014` image (CentOS 7), so everything it bundles is built against glibc 2.17: Tcl/Tk 8.6, OpenSSL 3.5, PulseAudio 10, systemd 219 and an FFmpeg compiled on CentOS 7. That is what allows it to start on the oldest releases with glibc 2.17 (CentOS/RHEL 7, Debian 8, Ubuntu 13.04) and on anything newer. The price is a heavier build: the image ships a static CPython, while PyInstaller requires a shared `libpython`, so the build compiles CPython 3.11.18 with `--enable-shared` inside the container (cached in `build/linux-manylinux2014/python/`). Being based on an end-of-life distribution, it carries older libraries and more known vulnerabilities than the other two builds; use it only when the standard and old_distros builds do not start.

The build is made for the architecture of the computer that runs it; only x86_64 has been tested. The packing is done by PyInstaller; the AppImage is the official AppImage runtime (a pinned download) followed by a SquashFS image of the application.

### Windows

The build runs in an **MSYS2** shell, which provides the compiler for libusb and FFmpeg; the application itself is packed by PyInstaller with the normal Windows Python. Install first:
1. **Python 3.11** for Windows from [python.org](https://www.python.org/downloads/windows/) (with the `py` launcher);
2. **MSYS2** ([msys2.org](https://www.msys2.org)); then, in the **MSYS2 UCRT64** shell:
   ```bash
   pacman -S --needed make diffutils tar xz bzip2 curl git mingw-w64-ucrt-x86_64-gcc mingw-w64-ucrt-x86_64-pkgconf
   ```

Then, from the root of the project in the same shell, run `./script/build.sh` (or only the Windows part with `bash script/windows/build.sh`). Set the `PYTHON` variable if Python 3.11 is not reachable as `py -3.11`, for example `PYTHON=/c/Python311/python.exe`. The first build downloads and compiles libusb and a small FFmpeg with only what the recorder uses (microphone through DirectShow); the next builds reuse them (`build/windows/libusb/` and `build/windows/ffmpeg/`). Both are linked so that they need only Windows' own libraries. You get `dist/windows/TI-Nspire-Python-Link-windows-x86_64.zip`, which contains the `TI-Nspire-Python-Link` folder with the application (the unpacked application stays in `build/windows/dist/`).

---

## Project structure

```
ti-nspire-python-link/
├── main.py                       Entry point
├── launch-offline-libraries.sh   Offline venv setup and launch
├── launch.sh                     Online venv setup and launch
├── assets/
│   ├── icon.png                  Application icon, for every system
│   └── make_icon.py              Script that draws the icon
├── script/
│   ├── build.sh                  Builds the standalone apps (macOS, Linux or Windows)
│   ├── macos/                    macOS build (universal app)
│   ├── macos.spec                Alternative PyInstaller file for macOS, not used by build.sh
│   ├── linux/                    Linux build (Docker, FFmpeg, AppImage, udev rule)
│   ├── linux.spec                PyInstaller file of the Linux build
│   ├── windows/                  Windows build (MSYS2: libusb, FFmpeg)
│   ├── windows.spec              PyInstaller file of the Windows build
│   └── python/                   Python package (7z) for running from source, with its READMEs
├── .github/workflows/build.yml   Builds every app in GitHub Actions, releases them on tags
├── offline/
│   ├── README-OFFLINE.md         Maintenance guide (English and Italian)
│   └── libraries/                Local library cache (not in Git)
├── link/
│   ├── gui.py                    Tkinter GUI
│   ├── usb_device.py             Device manager and high-level file API
│   ├── protocol.py               USB protocol implementation
│   ├── screenshot.py             Screen capture decoding, PNG/JPG encoding
│   ├── live_view.py              Continuous screen capture
│   ├── recorder.py               Live view recording with ffmpeg
│   ├── keys.py                   Calculator key codes and computer keyboard mapping
│   ├── keypads.py                Keypads of each model (layout, labels, colours)
│   ├── remote.py                 Sending key presses in order
│   ├── clipboard.py              Copying images to the clipboard
│   ├── settings.py               Saved options
│   ├── languages/                UI strings (English, Italian)
│   └── debug_config.py           Debug logging setup (set DEBUG=1)
└── requirements.txt
```

---

## Development

The test suites in `test/` are plain `unittest` scripts (no extra test framework needed).

### Prerequisites
- The virtual environment with the dependencies installed (see [Setup](#setup)); run the commands below from the project root with that environment active (or use `.venv/bin/python` instead of `python`)
- **Device and GUI suites only:** a calculator connected via USB, **switched on, unlocked and on its home screen** (not in a document or a menu), with no other program using it (close the application, TI-Nspire software and other tools)
- **Linux:** the udev rule from [Linux USB Permissions](#linux-usb-permissions), so no root is needed (`script/linux/69-ti-nspire-python-link.rules`)
- **GUI suite only:** a graphical session (a display); it opens the real window. The offline suites also use a display for a few widget tests, which are skipped when there is none
- Optional: `ffmpeg` (and `ffprobe`) for the recording tests; they are skipped when it is missing. The tests that record the microphone are skipped when the computer has no microphone

### The suites

| Suite | Calculator | What it covers |
|---|---|---|
| `test/test_protocol_offline.py` | no | USB packet layer and parsers of the calculator replies (the device-info bytes are a real capture whose calculator ID was replaced by a dummy one) |
| `test/test_features_offline.py` | no | screenshots and image formats, settings, quick-save names, recording, backup archives, live view, clipboard, remote-control keys and keypads, file list sorting, copy/move clipboard and Paste button, numbered copy names, button hover and wrapping, and the saved file-view options |
| `test/test_device_ops.py` | yes | every device operation of `NspireDevice` / `DeviceManager` (files, folders, copy, move, duplicate in place, rename, backup and restore, screenshots, live view, recording) |
| `test/test_gui_ops.py` | yes | the real window driven like a user (dialogs replaced by fakes): file browser, sorting, dual mode, copy/move/paste clipboard, transfers, backup and restore, screenshot panel, options, remote control, language change. The Tk main loop runs in the main thread and the tests in a background thread |

```bash
python test/test_protocol_offline.py
python test/test_features_offline.py
python test/test_device_ops.py
python test/test_gui_ops.py            # opens the GUI
```

The offline and device suites are normal `unittest` scripts, so a single test class or method can be run with the standard syntax, for example `python test/test_device_ops.py TestListDir.test_list_root` (add `-v` for the name of every test).

The GUI suite accepts one or more name patterns and runs only the tests whose name (class or method) contains one of them:
```bash
python test/test_gui_ops.py Sorting DualMode      # only the sorting and dual-mode tests
python test/test_gui_ops.py TestMoveSelected
```

### Without a calculator: the simulator

The device and GUI suites can also run against a simulated calculator, `test/simulator.py`, so that they work without a calculator (this is how GitHub Actions runs them). Set `TI_NSPIRE_SIMULATOR` to the model to simulate, `cx` (TI-Nspire CX CAS) or `cx2` (CX II CAS):
```bash
TI_NSPIRE_SIMULATOR=cx python test/test_device_ops.py
TI_NSPIRE_SIMULATOR=cx2 python test/test_gui_ops.py
```
On a Linux computer without a graphical session, run the GUI suite with `xvfb-run -a -s "-screen 0 1920x1080x24"` in front.

The simulator takes the place of libusb, under pyusb: the application code runs unchanged, down to the USB packets. It simulates the USB link (NavNet packets with their acknowledgements on the CX, NNSE frames on the CX II), the device information, screenshots, key presses and pointer events, and a calculator file system that behaves as a real one does (names that ignore upper and lower case, only `.tns` files, at most 10 nested folders, native copy limited to 32 KiB, `NspireLogs.zip` that never answers). The screen is a simple menu whose selected row follows the arrow keys.

The simulator answers as the code expects, so it finds regressions but cannot prove that a real calculator agrees: run the suites on a real calculator too before a release. The three tests that click in the calculator's Documents browser are skipped with the simulator; a test that only runs with the simulator checks that key presses and pointer events reach the calculator as sent. The CX II link layer follows libnspire and has never been compared with a real CX II.

### What the tests touch
- On the calculator, the device and GUI suites only create and use the `/_devtest`, `/_devtest2`, `/_guitest` and `/_guitest2` folders, and delete them when they finish (also after a failure). Apart from that the tests only read from the calculator (the full-backup tests read all its files and write the archive on the computer, in a temporary folder) and press navigation keys on it (Home and the arrows): this is why it must be on the home screen. No document or file outside those folders is changed
- On the computer the tests only write in temporary folders, which they remove. The settings are isolated: the GUI and offline suites set `TI_NSPIRE_LINK_CONFIG_DIR` to a temporary folder, so your real settings are never read or changed, and the quick-save folder is a temporary one, never your Pictures folder
- The calculator OS upload test is always skipped: it would flash the OS of a real calculator

## Debugging

### Enabling logging

To see what happens during USB communication, run the application with:

```bash
DEBUG=1 python main.py
```

This will show:
- Detected USB endpoints
- Sent and received packets
- Detailed errors

### What to look for

1. **USB endpoints**: Verify that the detected endpoints are correct
2. **Sent packets**: Check the format of the data being sent
3. **Responses**: See whether the calculator responds and in what format
4. **Errors**: Note specific errors (timeout, device disconnected, etc.)

---

## Troubleshooting

| Problem | Suggested fix |
|---|---|
| `No module named 'usb'` | Activate the virtual environment and run `pip install pyusb` |
| Permission denied | Check that `/etc/udev/rules.d/69-ti-nspire-python-link.rules` exists and is numbered below `70`; reload udev and replug the calculator |
| No devices found | Verify the USB cable and udev rules; try unplugging and replugging the calculator |
| Device detected but cannot open | Check udev permissions; log out and back in after creating the rule file |
| Drag-and-drop not working | Reinstall dependencies: `pip install -r requirements.txt` |
| "JPG needs the Pillow library" | `pip install -r requirements.txt`, or choose PNG in ⚙ Options |
| Recording not available | Install `ffmpeg` |
| Clipboard copy not available | `pip install -r requirements.txt`; on Wayland without X11 support install `wl-clipboard` |
| The Linux AppImage does not start ("Cannot mount AppImage") | Install FUSE (`fuse3`, or `libfuse2` on older systems), or start it with `APPIMAGE_EXTRACT_AND_RUN=1 ./TI-Nspire-Python-Link-linux-x86_64.AppImage` |
| macOS says the app cannot be opened or is damaged | The app is not signed with a developer certificate: see the first-start steps in [macOS: app](#2-macos-app) |
| No devices found on Windows | Install the WinUSB driver for the calculator with Zadig: see [Windows: app](#3-windows-app) |
| Windows protected your PC (SmartScreen) | The app is not signed: choose **More info**, then **Run anyway** |


---

## License

Copyright (C) 2026 Luigi De Paola

TI-Nspire Python Link is free software: you can redistribute it and/or modify it under the
terms of the GNU General Public License v3.0 (GPL-3.0).

---

## Contributors

- [Old-iddi](https://github.com/Old-iddi): CX II / CX II CAS support and screenshot function
- [lolgab](https://github.com/lolgab): Windows app and automatic builds and releases with GitHub Actions

Code and data from other free projects, used under their licences (compatible with GPL-3.0):

- [libticalcs](https://github.com/debrouxl/tilibs) (TiLP project, GPL v2 or later): the remote control key codes come from `keysnsp.h` (© 2016 Lionel Debroux) and the key-press packet format from `nsp_cmd.cc` (`nsp_cmd_s_key`, © 1999-2005 Romain Liévin).
- [libnspire](https://github.com/Vogtinator/libnspire) (GPL v3 or later): the NNSE transport of the CX II / CX II CAS (`cx2.cpp`) and the battery, hardware type and run level codes of the calculator information.

</details>

<details>
<summary><b>IT Italiano</b></summary>

<p align="center">
  <img src="readme-images/icon.png" width="128" height="128" alt="Icona TI-Nspire Python Link">
</p>

<h1 align="center">TI-Nspire Python Link</h1>

<p align="center">
  <b>TI-Nspire Python Link</b> è un'applicazione desktop gratuita per gestire i file delle calcolatrici grafiche <b>TI-Nspire</b> tramite USB. Offre un file manager grafico che consente di esplorare il file system della calcolatrice, trasferire file e cartelle da e verso il computer e consultare le informazioni del dispositivo - il tutto senza software proprietario.
</p>

Questo progetto è nato perché avevo bisogno di un file manager per TI-Nspire che funzionasse su **Linux**.

Un ulteriore vantaggio dello sviluppo dell'applicazione in **Python** è la possibilità di eseguirla praticamente su qualsiasi sistema operativo (Windows, macOS, Linux e altri) purché siano disponibili Python 3 e le dipendenze richieste.

## Schermate

<div align="center">

[<img src="readme-images/main-window.png" width="720" alt="Finestra principale: file manager a due pannelli, informazioni calcolatrice e controlli screenshot">](readme-images/main-window.png)

*Finestra principale: file manager a due pannelli, informazioni calcolatrice e controlli screenshot.*

[<img src="readme-images/screenshot-live-view.png" width="720" alt="Anteprima screenshot e diretta">](readme-images/screenshot-live-view.png)

*Anteprima screenshot e diretta dello schermo della calcolatrice.*

[<img src="readme-images/remote-control.png" width="720" alt="Finestra di controllo remoto">](readme-images/remote-control.png)

*Controllo remoto: schermo della calcolatrice e tastiera virtuale.*

[<img src="readme-images/options.png" width="720" alt="Opzioni di screenshot e registrazione">](readme-images/options.png)

*Opzioni di screenshot e registrazione.*

---

</div>

## Modi per usare l'applicazione

Puoi usare TI-Nspire Python Link in quattro modi. Le app già pronte (1, 2 e 3) non richiedono Python né altro da installare: Python, le librerie e ffmpeg (per registrare) sono già dentro. Scaricale dalla [pagina delle Release](https://github.com/depaolaluigi123/TI-Nspire-Python-Link/releases).

### 1. Linux: AppImage o archivio

Vengono pubblicate tre build: quella **standard** (`TI-Nspire-Python-Link-linux-x86_64.7z` / `.AppImage`) richiede glibc 2.30 o successiva; quella **old_distros** (`...-old_distros.7z` / `.AppImage`) funziona sulle distribuzioni più vecchie con glibc 2.28 o successiva; quella **manylinux2014** (`...-manylinux2014.7z` / `.AppImage`) arriva fino a glibc 2.17; le release più vecchie supportate sono CentOS/RHEL 7, Debian 8 e Ubuntu 13.04, e qualsiasi distribuzione con glibc 2.17 o successiva funziona. Usa la standard, a meno che il programma non si avvii: in quel caso prova la old_distros e infine la manylinux2014.

- **AppImage** (`TI-Nspire-Python-Link-linux-x86_64.AppImage`, oppure `...-old_distros.AppImage`, oppure `...-manylinux2014.AppImage`): un unico file. Rendilo eseguibile e avvialo:
  ```bash
  chmod +x TI-Nspire-Python-Link-linux-x86_64.AppImage
  ./TI-Nspire-Python-Link-linux-x86_64.AppImage
  ```
  Richiede FUSE, che le distribuzioni desktop di solito hanno (pacchetto `fuse3`, oppure `libfuse2` sui sistemi più vecchi). Senza FUSE avvialo con `APPIMAGE_EXTRACT_AND_RUN=1 ./TI-Nspire-Python-Link-linux-x86_64.AppImage`.
- **Archivio** (`TI-Nspire-Python-Link-linux-x86_64.7z`): una cartella con la stessa applicazione. Estraila (con 7-Zip; su Debian/Ubuntu `sudo apt install p7zip-full`) e avvia il programma al suo interno:
  ```bash
  7z x TI-Nspire-Python-Link-linux-x86_64.7z
  ./TI-Nspire-Python-Link/TI-Nspire-Python-Link
  ```
  Tieni la cartella intera: il programma ha bisogno della cartella `_internal` accanto a sé. La cartella contiene anche il file della regola udev (vedi [Permessi USB su Linux](#permessi-usb-su-linux)).

Requisiti: un Linux desktop a 64 bit (x86_64), con glibc 2.30 o successiva per la build standard (per esempio Ubuntu 20.04 o Debian 11 e versioni più recenti), glibc 2.28 o successiva per la build old_distros (per esempio Debian 10 o RHEL/Rocky 8) oppure glibc 2.17 o successiva per la build manylinux2014 (le più vecchie: CentOS/RHEL 7, Debian 8, Ubuntu 13.04). L'unica cosa da configurare è la **regola udev** che permette all'utente di raggiungere la calcolatrice senza root: si fa una volta sola, come descritto in [Permessi USB su Linux](#permessi-usb-su-linux).

### 2. macOS: app

Scarica `TI-Nspire-Python-Link-macos.7z`, estrailo (con un'app che apre i file `.7z`, oppure con 7-Zip: `brew install sevenzip`, poi `7zz x TI-Nspire-Python-Link-macos.7z`) e sposta **TI-Nspire Python Link.app** in Applicazioni. Funziona sui Mac Intel (macOS 10.14 o successivo) e su Apple Silicon (macOS 11 o successivo) e include tutto, anche ffmpeg. Non serve configurare nessun permesso USB.

L'app non è firmata con un certificato Apple Developer (ha solo una firma locale e non è notarizzata), quindi la prima volta macOS la blocca. Per aprirla comunque, fai una di queste cose:
- clicca sull'app tenendo premuto Ctrl, scegli **Apri** e conferma;
- su macOS 15 o successivo: prova ad aprirla, poi vai in **Impostazioni di Sistema → Privacy e sicurezza** e scegli **Apri comunque**;
- oppure esegui nel Terminale `xattr -dr com.apple.quarantine "/Applications/TI-Nspire Python Link.app"`.

Se registri con il microfono, la prima volta macOS chiede il permesso.

### 3. Windows: app

Scarica `TI-Nspire-Python-Link-windows-x86_64.7z`, estrailo (con [7-Zip](https://www.7-zip.org), oppure con Esplora file nelle versioni recenti di Windows 11) e avvia `TI-Nspire-Python-Link.exe` nella cartella `TI-Nspire-Python-Link`. Tieni la cartella intera: il programma ha bisogno della cartella `_internal` accanto a sé. Funziona su Windows 10 e 11 a 64 bit e include tutto, anche ffmpeg.

L'app non è firmata, quindi la prima volta Windows SmartScreen può mostrare un avviso: scegli **Ulteriori informazioni** e poi **Esegui comunque**.

L'unica cosa da configurare, una volta per computer, è il **driver WinUSB** per la calcolatrice, che serve a libusb:
1. collega la calcolatrice e accendila;
2. scarica [Zadig](https://zadig.akeo.ie) e avvialo;
3. scegli **Options → List All Devices** e seleziona la calcolatrice ("TI-Nspire" o simile);
4. scegli **WinUSB** come driver di destinazione e premi **Install Driver** (oppure **Replace Driver**).

Il software TI-Nspire di Texas Instruments usa un suo driver: dopo la modifica non vede più la calcolatrice. Per tornare indietro apri Gestione dispositivi, fai clic destro sulla calcolatrice, scegli **Disinstalla dispositivo**, spunta **Elimina il software del driver per questo dispositivo** e ricollega la calcolatrice.

L'app per Windows è la più recente delle tre: se qualcosa non funziona, apri una issue.

### 4. Qualsiasi sistema con Python (Windows, macOS, Linux)

Avvia il programma dal codice sorgente con Python, seguendo la guida qui sotto (**Requisiti**, **Installazione**, **Avvio dell'applicazione**). Il modo più semplice per ottenere il programma è `TI-Nspire-Python-Link-python.7z` nella pagina delle Release (estrailo con 7-Zip): contiene solo i sorgenti, gli script di avvio, la regola udev e un README semplificato.

---

## Funzionalità

### Gestione file
- **Esplorazione** del filesystem della calcolatrice con barra del percorso, navigazione indietro e aggiornamento
- **Caricamento** di singoli file o intere cartelle dal computer
- **Download** degli elementi o delle cartelle selezionate sul computer
- **Copia**, **spostamento**, **rinomina** ed **eliminazione** di file e directory (copia, spostamento e rinomina non sovrascrivono mai un elemento esistente; il caricamento chiede conferma prima di sostituire dei file). **Copia** e **Sposta** (anche nel menu del tasto destro) mettono gli elementi selezionati negli appunti; apri la cartella di destinazione e premi **Incolla** per copiarli o spostarli lì. Le scorciatoie da tastiera **Ctrl+C**, **Ctrl+X** (sposta) e **Ctrl+V** funzionano sull'elenco file che ha il focus (**Cmd** su macOS); **Canc** o **Backspace** elimina gli elementi selezionati (con la solita conferma); nella casella del percorso tutti questi tasti mantengono il loro significato normale di testo. Incollare una copia in una cartella che contiene già file con lo stesso nome chiede cosa fare: **Annulla**, **Mantieni entrambi** (i nuovi file ricevono un numero, le cartelle vengono unite) oppure **Sostituisci** (i file esistenti vengono sovrascritti in modo sicuro; un file e una cartella con lo stesso nome non vengono mai sovrascritti, la copia viene numerata). Gli elementi eliminati o rinominati dopo Copia/Sposta escono da soli dagli appunti. Una selezione copiata si può incollare più volte, in cartelle diverse; una spostata una volta sola. Incollare uno spostamento nella cartella da cui provengono gli elementi non fa nulla, ma li seleziona. Incollare una copia nella stessa cartella chiede prima conferma: i file vengono copiati come `nome (1).est` (poi `(2)` e così via) e le cartelle vengono unite a se stesse ricorsivamente. Una cartella non si può incollare in se stessa o nelle sue sottocartelle
- **Creazione di nuove cartelle** sulla calcolatrice
- **Operazioni con selezione multipla** per lavori in batch
- **Calcolo automatico della dimensione delle directory** nell'elenco file
- **Ordinamento**: clicca l'intestazione **Nome**, **Dimensione** o **Modificato** per ordinare per quella colonna; cliccala di nuovo per invertire l'ordine. Una freccia (▲ crescente, ▼ decrescente) indica la colonna ordinata. Le cartelle restano sempre sopra i file, in entrambe le direzioni; i nomi vengono confrontati senza distinguere maiuscole e minuscole, e le cartelle si riordinano man mano che ne viene calcolata la dimensione
- **Modalità doppia** (vista file system divisa): nel riquadro **Vista file system** sopra l'elenco file, spunta **Modalità doppia** per mostrare due pannelli file, ognuno con la propria cartella, barra del percorso e pulsanti, e scegli **Sinistra / Destra** oppure **Sopra / Sotto**. Trascina file o cartelle da un pannello all'altro (o su una cartella dell'altro pannello), oppure copia o sposta in un pannello e incolla nell'altro (gli appunti sono condivisi tra i due pannelli). Dopo ogni modifica entrambi i pannelli vengono aggiornati. Cartelle, ordinamento, orientamento e modalità doppia vengono ricordati (gli ultimi due anche tra una sessione e l'altra)
- Colonna con la **data di modifica** (vedi la nota più sotto)
- **Backup** dell'intera calcolatrice in un archivio `.zip` e **ripristino** da esso (pulsanti nel pannello della calcolatrice). Il ripristino chiede conferma, controlla prima lo spazio libero e sostituisce solo i file con lo stesso nome, lasciando intatto tutto il resto. Entrambi si possono interrompere con il pulsante Interrompi della finestra di avanzamento: un backup interrotto non lascia nessun file sul computer, un ripristino interrotto lascia sulla calcolatrice i file già copiati (il file in trasferimento viene sempre completato). Vengono salvati solo i file `.tns`, gli unici che la calcolatrice accetta indietro. I file di sistema come `NspireLogs.zip` vengono esclusi ed elencati alla fine

### Trascinamento (drag and drop)
Quando [tkinterdnd2](https://github.com/pmgagne/tkinterdnd2) è installato (incluso in `requirements.txt`):
- Trascina file o cartelle dal desktop alla finestra del programma per caricarli
- Trascina elementi all'interno della gui per spostarli in un'altra cartella
- Trascina elementi fuori dalla finestra dell'applicazione per scaricarli sul computer

### Supporto dispositivi
- Rilevamento automatico del dispositivo USB con monitoraggio hot-plug
- Compatibile con i modelli TI-Nspire classici (Clickpad, Touchpad, CX, CX CAS)
- Supporto alle **CX II / CX II CAS** tramite il livello di trasporto USB aggiuntivo NNSE (come in `cx2.cpp` di libnspire)
- Visualizzazione del nome della calcolatrice, versione del sistema operativo, utilizzo dello storage e della RAM e stato della batteria. La calcolatrice comunica solo uno stato (OK, scarica, alimentazione esterna), non una percentuale; alcuni modelli, come la CX, non comunicano nulla

Le calcolatrici senza orologio (CX, CX CAS) contano le date dall'accensione: per loro le date non hanno significato e vengono mostrate come "—".

### Screenshot, diretta e registrazione
- **Screenshot** dello schermo della calcolatrice, con anteprima, salvati in **JPG** (predefinito, qualità 80%) o **PNG**. Qualità e compressione si impostano in **⚙ Opzioni**
- **Copia negli appunti** dopo ogni cattura (facoltativa). Vedi la nota più sotto
- **Salvataggio rapido** (facoltativo): ogni cattura viene salvata senza domande in una cartella e con un nome scelti nelle opzioni. La cartella si può scrivere o scegliere con **Sfoglia…**, ed entrambi vengono ricordati per le sessioni successive. Se la cartella non esiste, il programma propone di crearla. Se il file esiste già, puoi sostituirlo, tenerli entrambi (`nome (2).jpg`) o annullare
- **Diretta** dello schermo della calcolatrice (circa 2–3 fotogrammi al secondo via USB sulla CX). Le operazioni sui file continuano a funzionare durante la diretta
- **Registrazione** della diretta in **MP4** o **MKV**, di default solo video. Si può registrare anche il microfono: sceglilo nelle opzioni e, se serve, abbassane il volume (da 0 dB fino a −40 dB)
- **Telecomando** (pulsante 🎮): una finestra mostra lo schermo ingrandito accanto alla tastiera del modello collegato (TI-Nspire CX / CX CAS, CX II / CX II CAS, Touchpad o Clickpad, scelta in automatico e modificabile). La tastiera ha gli stessi tasti, le stesse scritte e gli stessi colori della calcolatrice, disegnati con forme semplici (non è una sua immagine); le piccole scritte sopra i tasti (sui tasti, nella Clickpad) sono le funzioni con ctrl. I tasti che clicchi, o che scrivi con la tastiera del computer, vengono premuti sulla calcolatrice; ctrl + shift attiva le maiuscole (CAPS). Dalla tastiera funzionano lettere, numeri, operatori, frecce, Invio, Esc, Tab e Backspace; Ctrl+Invio dà il risultato approssimato. Il clic sinistro su un punto dell'immagine dello schermo sposta lì il puntatore del touchpad della calcolatrice e fa clic (tasto OK), ad esempio per selezionare un file nell'esplora documenti. Lo schermo si aggiorna 2–3 volte al secondo, quindi l'effetto di ogni tasto si vede dopo un attimo. Sotto lo schermo ci sono gli stessi pulsanti Cattura schermo, Salva, Registra e Opzioni della finestra principale

> **Nota sul telecomando.** La pressione dei tasti usa un servizio USB della calcolatrice che Texas Instruments non documenta. Il suo formato viene da [libticalcs](https://github.com/debrouxl/tilibs) (progetto TiLP). È stato provato su una TI-Nspire CX CAS con OS 4.5.3, l'unica tastiera che si è potuta provare: lì funzionano tutti i tasti, compresi trig ed e^x, i cui codici sono stati trovati provando i numeri di tasto liberi. Non esiste un codice per il tasto scratchpad, per l'aiuto (ctrl + trig) e per capture (ctrl + .): la tastiera lo segnala quando vengono cliccati. Lo spegnimento (ctrl + on) non viene mai inviato. Le tastiere CX II, Touchpad e Clickpad usano gli stessi codici ma non sono state provate su quelle calcolatrici.

> **Nota sugli appunti.** Le immagini vengono copiate con la libreria Python [copykitten](https://pypi.org/project/copykitten/), installata insieme alle altre dipendenze: così non serve nessun programma del sistema operativo, su Windows, macOS e Linux (X11). Su Linux il contenuto degli appunti normalmente appartiene al programma che l'ha copiato e sparisce quando quel programma viene chiuso. Per evitarlo, la copia lascia un piccolo processo in background che mantiene l'immagine disponibile anche dopo la chiusura di TI-Nspire Python Link. Il processo termina da solo appena si copia qualcos'altro. Solo se la libreria non si può usare (per esempio in una sessione Wayland senza supporto X11) vengono usati `wl-copy` o `xclip`, se installati.

Le opzioni vengono salvate in `~/.config/ti-nspire-python-link/settings.json` (`%APPDATA%\ti-nspire-python-link` su Windows).

### Operazioni sui file affidabili
Il protocollo USB della TI-Nspire ha limiti pratici sull'hardware reale (ad esempio, i comandi di copia nativi falliscono oltre 32 KiB e le directory vuote devono essere eliminate prima di rimuovere una cartella). TI-Nspire Python Link rileva questi casi e applica fallback trasparenti: lettura/scrittura per file di grandi dimensioni, eliminazione e copia ricorsive costruite a partire da comandi più semplici.

La calcolatrice memorizza solo file `.tns`: gli altri file vengono rifiutati dalla calcolatrice stessa (caricando una cartella vengono saltati ed elencati al termine). Il suo file system non distingue maiuscole e minuscole: è comunque possibile rinominare un file cambiando solo maiuscole/minuscole. Le cartelle possono essere annidate al massimo su 10 livelli.

### Lingue
- L'interfaccia è disponibile in **inglese** (lingua predefinita) e **italiano**
- Cambia lingua dal selettore **Lingua** nel pannello sinistro della finestra principale

---

## Calcolatrici supportate

| Famiglia di modelli | USB Product ID |
|---|---|
| TI-Nspire (Clickpad, Touchpad, CX, CX CAS) | `0xE012` |
| TI-Nspire CX II / CX II CAS | `0xE022` |

Tutti i modelli utilizzano il vendor ID Texas Instruments `0x0451`.

---

## Requisiti

> Questa sezione e le successive fino a **Avvio dell'applicazione** descrivono il modo 4 (esecuzione dal sorgente con Python). Le app già pronte per Linux, macOS e Windows non ne hanno bisogno.

- **Python** 3.7 o versione successiva
- **libusb** (libreria di sistema per l'accesso USB)
- Pacchetti Python elencati in `requirements.txt`:
  - `pyusb` - comunicazione USB
  - `tkinterdnd2` - supporto drag-and-drop nell'interfaccia grafica
  - `Pillow` - screenshot in JPG (il PNG funziona anche senza)
  - `copykitten` - copia degli screenshot negli appunti
- **tkinter** - installare il pacchetto di sistema `python3-tk` se non è già disponibile
- Facoltativi:
  - **ffmpeg** - serve solo per registrare la diretta
  - **wl-clipboard** o **xclip** - solo per gli appunti su Linux, quando copykitten non si può usare (es. Wayland senza supporto X11)

### Pacchetti di sistema

**Debian / Ubuntu / Mint**
```bash
sudo apt-get update
sudo apt-get install python3-venv python3-pip python3-tk libusb-1.0-0-dev
# facoltativo: registrazione
sudo apt-get install ffmpeg
```

---

## Installazione

1. **Clona il repository:**
```bash
git clone https://github.com/depaolaluigi123/TI-Nspire-Python-Link.git
```

2. **Crea un ambiente virtuale (consigliato):**
```bash
python3 -m venv .venv
```

3. **Attiva l'ambiente virtuale:**
```bash
source .venv/bin/activate
```

4. **Installa le dipendenze Python:**
```bash
pip install -r requirements.txt
```

## Dipendenze offline (opzionale)

È possibile scaricare i pacchetti Python una volta sola e conservarli in `offline/libraries/` come librerie locali. In questo modo puoi ricreare l'ambiente virtuale quando serve e installare **sempre quelle versioni salvate**, senza contattare PyPI.

È utile perché `pip install -r requirements.txt` può installare **versioni più recenti** nel tempo. L'applicazione è testata con versioni specifiche delle librerie; un aggiornamento imprevisto può rompere la compatibilità. Tenere una copia offline delle versioni che funzionano garantisce di poter eseguire il programma anche in futuro, anche se i pacchetti upstream sono cambiati.

**Scarica le librerie** (serve internet, una volta):

```bash
pip download -r requirements.txt -d offline/libraries
```

Consulta [`offline/README-OFFLINE.md`](offline/README-OFFLINE.md) per le istruzioni complete di manutenzione.

**Avvio con installazione offline** (crea `.venv` se manca, installa da `offline/libraries/`, poi avvia l'app):

```bash
./launch-offline-libraries.sh
```

Le librerie in `offline/libraries/` non sono nel repository Git (viene tracciata solo la struttura della cartella). Dopo il clone, scaricale in locale o copiale da un backup.

## Permessi USB su Linux

Su Linux sono necessarie regole udev per accedere alla calcolatrice senza privilegi di root. Vale per ogni modo di usare l'applicazione (l'archivio per Linux contiene già il file delle regole, `69-ti-nspire-python-link.rules`: copialo in `/etc/udev/rules.d/` e segui i punti 3 e 4 qui sotto). Il nome del file **deve** iniziare con un numero minore di `70` (ad es. `69-ti-nspire-python-link.rules`) in modo che venga eseguito prima di `70-uaccess.rules` di systemd, che concede l'accesso USB all'utente connesso per i dispositivi contrassegnati come PDA.

1. **Crea il file delle regole udev:**
```bash
sudo nano /etc/udev/rules.d/69-ti-nspire-python-link.rules
```

2. **Aggiungi le seguenti righe:**
```
# TI-Nspire
SUBSYSTEM=="usb", ATTR{idVendor}=="0451", ATTR{idProduct}=="e012", ENV{ID_PDA}="1"
# TI-Nspire CX II
SUBSYSTEM=="usb", ATTR{idVendor}=="0451", ATTR{idProduct}=="e022", ENV{ID_PDA}="1"
```

3. **Ricarica le regole udev:**
```bash
sudo udevadm control --reload-rules
sudo udevadm trigger
```

4. **Scollega e ricollega la calcolatrice**

## Avvio dell'applicazione

Avvia l'applicazione con:
```bash
python main.py
```

---

## Creare le app standalone

Le app già pronte si creano con un solo script, che capisce da solo se è eseguito su macOS, Linux o Windows (ogni app si può creare solo sul proprio sistema). Lo script crea solo le app, non le avvia:

```bash
./script/build.sh
```

Tutto ciò che lo script scarica viene controllato con un hash SHA-256 scritto negli script, e i pacchetti Python vengono installati con `--require-hashes`: un file diverso da quello atteso viene rifiutato. I risultati finiscono in `dist/`; i file intermedi vanno in `build/` e vengono riutilizzati dalle build successive. Nessuna delle due cartelle è nel repository Git. L'accesso a internet serve solo alla prima build.

Su tutti i sistemi lo script crea sempre anche `dist/TI-Nspire-Python-Link-python.7z`: solo il programma (sorgenti, script di avvio, regola udev, un README semplificato e la guida alle librerie offline, in inglese e italiano), da usare con Python e un ambiente virtuale. Non è legato a un sistema operativo; le librerie offline non sono incluse, perché dipendono dal sistema operativo e dalla versione di Python.

### macOS

Va creata su un Mac, da un clone del repository (il numero di versione viene preso dai tag di Git: il tag `v1.0` dà la versione `1.0`). Installa prima:
1. gli **Xcode Command Line Tools**: `xcode-select --install`
2. **Homebrew** ([brew.sh](https://brew.sh)) e poi `brew install tcl-tk@8`. Gli header di Tcl/Tk 8.6 servono per compilare il drag and drop per Apple Silicon; se sono installati altrove, imposta la variabile `TK86_INCLUDE` con la loro cartella.

Tutto il resto lo scarica lo script: l'installer di Python 3.11 da python.org, i sorgenti di FFmpeg, libusb e tkdnd e i pacchetti Python. Li compila per Intel e Apple Silicon e li unisce in un'unica app. Ottieni:
- `dist/TI-Nspire Python Link.app`: l'applicazione
- `dist/TI-Nspire Python Link.7z`: la stessa app compressa, il file da caricare sulla pagina delle Release

### Linux

La build gira in container **Docker**. Vengono prodotte tre varianti:
- `standard`: basata su Debian 11, per glibc 2.30 o successiva.
- `old_distros`: basata su Debian 10, per glibc 2.28 o successiva. Serve per le distribuzioni più vecchie su cui la standard non parte, come Debian 10 e RHEL/Rocky/AlmaLinux 8; non arriva fino a Debian 9, Ubuntu 18.04 o CentOS 7 (la loro glibc è precedente alla 2.28).
- `manylinux2014`: basata su CentOS 7, per glibc 2.17 o successiva. È la build di massima compatibilità: le release più vecchie supportate sono CentOS/RHEL 7, Debian 8 e Ubuntu 13.04, e qualsiasi distribuzione con glibc 2.17 o successiva funziona. È la build più costosa: il container non ha un Python condiviso, quindi la build compila CPython 3.11 dai sorgenti.

Docker è l'unica cosa da installare:
```bash
sudo apt-get install docker.io
sudo usermod -aG docker $USER      # poi esci e rientra nella sessione
```
La prima build scarica le immagini dei container (circa 1 GB ciascuna) e compila un FFmpeg ridotto con solo ciò che serve al registratore; le build successive lo riutilizzano (`build/linux-standard/ffmpeg/`, `build/linux-old_distros/ffmpeg/` e `build/linux-manylinux2014/ffmpeg/`). La build manylinux2014 compila una volta anche un CPython condiviso, conservato in `build/linux-manylinux2014/python/`. In `dist/` ottieni una cartella per variante, contenente solo l'archivio e l'AppImage (l'applicazione già estratta resta in `build/`):
- `linux-standard/TI-Nspire-Python-Link-linux-x86_64.7z`
- `linux-standard/TI-Nspire-Python-Link-linux-x86_64.AppImage`
- `linux-old_distros/TI-Nspire-Python-Link-linux-x86_64-old_distros.7z`
- `linux-old_distros/TI-Nspire-Python-Link-linux-x86_64-old_distros.AppImage`
- `linux-manylinux2014/TI-Nspire-Python-Link-linux-x86_64-manylinux2014.7z`
- `linux-manylinux2014/TI-Nspire-Python-Link-linux-x86_64-manylinux2014.AppImage`

**In cosa consiste `old_distros`.** È la stessa applicazione, ma PyInstaller gira dentro Debian 10 invece che Debian 11. Poiché PyInstaller include nel bundle le librerie non di sistema trovate sul sistema di build, il pacchetto richiede glibc 2.28 invece di 2.30 e si porta dietro librerie più vecchie: PulseAudio 12.2, systemd 241, Tcl/Tk 8.6.9 e un FFmpeg compilato contro Debian 10. È proprio questo che gli permette di partire sulle distribuzioni più vecchie. Funziona anche su quelle moderne (la glibc è retrocompatibile), ma lì è preferibile la standard, che contiene librerie più recenti e meno vulnerabilità note. La base Debian 10 è a fine vita e non riceve aggiornamenti di sicurezza: considera quindi `old_distros` una build di compatibilità, non quella predefinita. Lo script dell'AppImage si adatta al `mksquashfs` più vecchio (zstd se disponibile, altrimenti gzip, che anche il runtime AppImage sa leggere; niente `-quiet` se non supportato). FUSE e la regola udev funzionano allo stesso modo.

**In cosa consiste `manylinux2014`.** Gira nell'immagine ufficiale PyPA `manylinux2014` (CentOS 7), quindi tutto ciò che include è compilato contro glibc 2.17: Tcl/Tk 8.6, OpenSSL 3.5, PulseAudio 10, systemd 219 e un FFmpeg compilato su CentOS 7. È questo che le permette di partire sulle release più vecchie con glibc 2.17 (CentOS/RHEL 7, Debian 8, Ubuntu 13.04) e su tutte quelle più recenti. Il prezzo è una build più pesante: l'immagine contiene un CPython statico, mentre PyInstaller richiede una `libpython` condivisa, perciò la build compila CPython 3.11.18 con `--enable-shared` dentro il container (in cache in `build/linux-manylinux2014/python/`). Essendo basata su una distribuzione a fine vita, porta con sé librerie più vecchie e più vulnerabilità note rispetto alle altre due build; usala solo quando standard e old_distros non partono.

La build è fatta per l'architettura del computer che la esegue; è stata provata solo x86_64. Il confezionamento lo fa PyInstaller; l'AppImage è il runtime ufficiale AppImage (un download con hash fissato) seguito da un'immagine SquashFS dell'applicazione.

### Windows

La build gira in una shell **MSYS2**, che fornisce il compilatore per libusb e FFmpeg; l'applicazione vera e propria viene confezionata da PyInstaller con il normale Python per Windows. Installa prima:
1. **Python 3.11** per Windows da [python.org](https://www.python.org/downloads/windows/) (con il launcher `py`);
2. **MSYS2** ([msys2.org](https://www.msys2.org)); poi, nella shell **MSYS2 UCRT64**:
   ```bash
   pacman -S --needed make diffutils tar xz bzip2 curl git mingw-w64-ucrt-x86_64-gcc mingw-w64-ucrt-x86_64-pkgconf
   ```

Poi, dalla cartella principale del progetto e nella stessa shell, esegui `./script/build.sh` (oppure solo la parte per Windows con `bash script/windows/build.sh`). Imposta la variabile `PYTHON` se Python 3.11 non si raggiunge come `py -3.11`, per esempio `PYTHON=/c/Python311/python.exe`. La prima build scarica e compila libusb e un piccolo FFmpeg con solo ciò che serve al registratore (microfono tramite DirectShow); le build successive li riutilizzano (`build/windows/libusb/` e `build/windows/ffmpeg/`). Entrambi sono collegati in modo da richiedere solo le librerie di Windows. Ottieni `dist/windows/TI-Nspire-Python-Link-windows-x86_64.zip`, che contiene la cartella `TI-Nspire-Python-Link` con l'applicazione (l'applicazione estratta resta in `build/windows/dist/`).

---

## Struttura del progetto

```
ti-nspire-python-link/
├── main.py                       Punto di ingresso
├── launch-offline-libraries.sh   Setup venv offline e avvio
├── launch.sh                     Setup venv online e avvio
├── assets/
│   ├── icon.png                  Icona dell'applicazione, per tutti i sistemi
│   └── make_icon.py              Script che disegna l'icona
├── script/
│   ├── build.sh                  Crea le app standalone (macOS, Linux o Windows)
│   ├── macos/                    Build per macOS (app universale)
│   ├── macos.spec                File PyInstaller alternativo per macOS, non usato da build.sh
│   ├── linux/                    Build per Linux (Docker, FFmpeg, AppImage, regola udev)
│   ├── linux.spec                File PyInstaller della build per Linux
│   ├── windows/                  Build per Windows (MSYS2: libusb, FFmpeg)
│   ├── windows.spec              File PyInstaller della build per Windows
│   └── python/                   Pacchetto Python (7z) per l'esecuzione dai sorgenti, con i suoi README
├── .github/workflows/build.yml   Crea tutte le app in GitHub Actions, le pubblica con i tag
├── offline/
│   ├── README-OFFLINE.md         Come scaricare e mantenere le librerie locali (inglese e italiano)
│   └── libraries/                Cache locale delle librerie (non in Git)
├── link/
│   ├── gui.py                    GUI Tkinter
│   ├── usb_device.py             Gestione dispositivo e API file di alto livello
│   ├── protocol.py               Implementazione del protocollo USB
│   ├── screenshot.py             Decodifica della schermata, codifica PNG/JPG
│   ├── live_view.py              Cattura continua dello schermo
│   ├── recorder.py               Registrazione della diretta con ffmpeg
│   ├── keys.py                   Codici dei tasti e corrispondenza con la tastiera del computer
│   ├── keypads.py                Tastiere di ogni modello (disposizione, scritte, colori)
│   ├── remote.py                 Invio ordinato della pressione dei tasti
│   ├── clipboard.py              Copia delle immagini negli appunti
│   ├── settings.py               Opzioni salvate
│   ├── languages/                Stringhe dell'interfaccia (inglese, italiano)
│   └── debug_config.py           Configurazione del logging di debug (imposta DEBUG=1)
└── requirements.txt
```

---

## Sviluppo

Le suite di test in `test/` sono semplici script `unittest` (non serve nessun framework di test aggiuntivo).

### Prerequisiti
- L'ambiente virtuale con le dipendenze installate (vedi [Installazione](#installazione)); esegui i comandi seguenti dalla cartella principale del progetto con quell'ambiente attivo (oppure usa `.venv/bin/python` al posto di `python`)
- **Solo suite di dispositivo e GUI:** una calcolatrice collegata via USB, **accesa, sbloccata e nella schermata iniziale** (non dentro un documento o un menu), che nessun altro programma stia usando (chiudi l'applicazione, il software TI-Nspire e altri strumenti)
- **Linux:** la regola udev descritta in [Permessi USB su Linux](#permessi-usb-su-linux), così non servono i privilegi di root (`script/linux/69-ti-nspire-python-link.rules`)
- **Solo suite GUI:** una sessione grafica (uno schermo); apre la finestra vera. Anche le suite offline usano uno schermo per alcuni test sui widget, che vengono saltati se non c'è
- Facoltativo: `ffmpeg` (e `ffprobe`) per i test di registrazione, saltati se manca. I test che registrano il microfono vengono saltati se il computer non ha un microfono

### Le suite

| Suite | Calcolatrice | Cosa verifica |
|---|---|---|
| `test/test_protocol_offline.py` | no | livello dei pacchetti USB e lettura delle risposte della calcolatrice (i byte delle informazioni sul dispositivo vengono da una vera acquisizione, con l'ID della calcolatrice sostituito da uno finto) |
| `test/test_features_offline.py` | no | screenshot e formati immagine, impostazioni, nomi del salvataggio rapido, registrazione, archivi di backup, diretta, appunti, tasti e tastiere del telecomando, ordinamento dell'elenco file, appunti di copia/sposta e pulsante Incolla, nomi numerati delle copie, evidenziazione e a capo dei pulsanti, opzioni salvate della vista file |
| `test/test_device_ops.py` | sì | ogni operazione di `NspireDevice` / `DeviceManager` (file, cartelle, copia, spostamento, duplicazione sul posto, rinomina, backup e ripristino, screenshot, diretta, registrazione) |
| `test/test_gui_ops.py` | sì | la finestra vera usata come farebbe una persona (con finestre di dialogo sostituite da finte): esplora file, ordinamento, modalità doppia, appunti copia/sposta/incolla, trasferimenti, backup e ripristino, pannello screenshot, opzioni, telecomando, cambio lingua. Il ciclo principale di Tk gira nel thread principale e i test in un thread separato |

```bash
python test/test_protocol_offline.py
python test/test_features_offline.py
python test/test_device_ops.py
python test/test_gui_ops.py            # apre la GUI
```

Le suite offline e di dispositivo sono normali script `unittest`: una singola classe o un singolo test si lancia con la sintassi standard, per esempio `python test/test_device_ops.py TestListDir.test_list_root` (aggiungi `-v` per vedere il nome di ogni test).

La suite GUI accetta uno o più testi da cercare e lancia solo i test il cui nome (classe o metodo) ne contiene uno:
```bash
python test/test_gui_ops.py Sorting DualMode      # solo i test di ordinamento e modalità doppia
python test/test_gui_ops.py TestMoveSelected
```

### Senza calcolatrice: il simulatore

Le suite di dispositivo e GUI possono girare anche con una calcolatrice simulata, `test/simulator.py`, così funzionano senza calcolatrice (è così che le esegue GitHub Actions). Imposta `TI_NSPIRE_SIMULATOR` con il modello da simulare, `cx` (TI-Nspire CX CAS) o `cx2` (CX II CAS):
```bash
TI_NSPIRE_SIMULATOR=cx python test/test_device_ops.py
TI_NSPIRE_SIMULATOR=cx2 python test/test_gui_ops.py
```
Su un computer Linux senza sessione grafica, lancia la suite GUI preceduta da `xvfb-run -a -s "-screen 0 1920x1080x24"`.

Il simulatore prende il posto di libusb, sotto pyusb: il codice dell'applicazione gira senza modifiche, fino ai pacchetti USB. Simula il collegamento USB (pacchetti NavNet con le loro conferme sulla CX, frame NNSE sulla CX II), le informazioni sul dispositivo, gli screenshot, i tasti premuti e gli eventi del puntatore, e un file system che si comporta come quello di una calcolatrice vera (nomi che non distinguono maiuscole e minuscole, solo file `.tns`, al massimo 10 cartelle annidate, copia nativa limitata a 32 KiB, `NspireLogs.zip` che non risponde mai). Lo schermo è un semplice menu la cui riga selezionata segue i tasti freccia.

Il simulatore risponde come il codice si aspetta, quindi trova le regressioni ma non può dimostrare che una calcolatrice vera sia d'accordo: prima di una release esegui le suite anche con una calcolatrice vera. I tre test che fanno clic nell'esplora documenti della calcolatrice vengono saltati con il simulatore; un test che gira solo con il simulatore verifica che tasti ed eventi del puntatore arrivino alla calcolatrice come sono stati inviati. Il livello di collegamento della CX II segue libnspire e non è mai stato confrontato con una CX II vera.

### Cosa toccano i test
- Sulla calcolatrice, le suite di dispositivo e GUI creano e usano solo le cartelle `/_devtest`, `/_devtest2`, `/_guitest` e `/_guitest2`, e le eliminano alla fine (anche dopo un errore). A parte questo i test si limitano a leggere dalla calcolatrice (i test del backup completo leggono tutti i suoi file e scrivono l'archivio sul computer, in una cartella temporanea) e a premere tasti di navigazione (Home e frecce): per questo deve essere nella schermata iniziale. Nessun documento né file fuori da quelle cartelle viene modificato
- Sul computer i test scrivono solo in cartelle temporanee, che poi rimuovono. Le impostazioni sono isolate: le suite GUI e offline impostano `TI_NSPIRE_LINK_CONFIG_DIR` su una cartella temporanea, quindi le tue impostazioni vere non vengono mai lette né modificate, e la cartella del salvataggio rapido è temporanea, mai la tua cartella Immagini
- Il test di invio del sistema operativo alla calcolatrice viene sempre saltato: riscriverebbe il sistema operativo di una calcolatrice vera

---

## Debug

### Abilitare il logging

Per vedere cosa succede durante la comunicazione USB, avvia l'applicazione con:

```bash
DEBUG=1 python main.py
```

Verranno mostrati:
- Gli endpoint USB rilevati
- I pacchetti inviati e ricevuti
- Errori dettagliati

### Cosa controllare

1. **Endpoint USB**: verifica che gli endpoint rilevati siano corretti
2. **Pacchetti inviati**: controlla il formato dei dati trasmessi
3. **Risposte**: verifica se la calcolatrice risponde e in quale formato
4. **Errori**: annota gli errori specifici (timeout, dispositivo disconnesso, ecc.)

---

## Risoluzione problemi

| Problema | Soluzione suggerita |
|---|---|
| `No module named 'usb'` | Attiva l'ambiente virtuale ed esegui `pip install pyusb` |
| Permission denied | Verifica che esista `/etc/udev/rules.d/69-ti-nspire-python-link.rules` e che sia numerato al di sotto di `70`; ricarica udev e ricollega la calcolatrice |
| No devices found | Controlla il cavo USB e le regole udev; prova a scollegare e ricollegare la calcolatrice |
| Device detected but cannot open | Verifica i permessi udev; esci e accedi di nuovo dopo aver creato il file delle regole |
| Drag-and-drop not working | Reinstalla le dipendenze: `pip install -r requirements.txt` |
| "Il formato JPG richiede la libreria Pillow" | `pip install -r requirements.txt`, oppure scegli PNG in ⚙ Opzioni |
| Registrazione non disponibile | Installa `ffmpeg` |
| Copia negli appunti non disponibile | `pip install -r requirements.txt`; su Wayland senza supporto X11 installa `wl-clipboard` |
| L'AppImage per Linux non si avvia ("Cannot mount AppImage") | Installa FUSE (`fuse3`, oppure `libfuse2` sui sistemi più vecchi), oppure avviala con `APPIMAGE_EXTRACT_AND_RUN=1 ./TI-Nspire-Python-Link-linux-x86_64.AppImage` |
| macOS dice che l'app non può essere aperta o è danneggiata | L'app non è firmata con un certificato sviluppatore: vedi i passaggi del primo avvio in [macOS: app](#2-macos-app-1) |
| Nessun dispositivo trovato su Windows | Installa il driver WinUSB per la calcolatrice con Zadig: vedi [Windows: app](#3-windows-app-1) |
| Windows ha protetto il PC (SmartScreen) | L'app non è firmata: scegli **Ulteriori informazioni**, poi **Esegui comunque** |


---

## Licenza

Copyright (C) 2026 Luigi De Paola

TI-Nspire Python Link è software libero: puoi redistribuirlo e/o modificarlo secondo i
termini della GNU General Public License v3.0 (GPL-3.0).

---

## Contributori

- [Old-iddi](https://github.com/Old-iddi): supporto alle CX II / CX II CAS e funzione di screenshot
- [lolgab](https://github.com/lolgab): app per Windows e build e release automatiche con GitHub Actions

Codice e dati da altri progetti liberi, usati secondo le loro licenze (compatibili con la GPL-3.0):

- [libticalcs](https://github.com/debrouxl/tilibs) (progetto TiLP, GPL v2 o successiva): i codici dei tasti del telecomando vengono da `keysnsp.h` (© 2016 Lionel Debroux) e il formato dei pacchetti di pressione dei tasti da `nsp_cmd.cc` (`nsp_cmd_s_key`, © 1999-2005 Romain Liévin).
- [libnspire](https://github.com/Vogtinator/libnspire) (GPL v3 o successiva): il trasporto NNSE di CX II / CX II CAS (`cx2.cpp`) e i codici di batteria, tipo di hardware e livello di esecuzione delle informazioni sulla calcolatrice.

</details>
