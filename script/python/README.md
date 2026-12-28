<details open>
<summary><b>EN English</b></summary>

# TI-Nspire Python Link (Python version)

**TI-Nspire Python Link** is a free desktop application for managing files on **TI-Nspire** graphing calculators over USB: browse the calculator's storage, transfer files and folders to and from your computer, take screenshots and inspect device information.

This folder contains the program to run from source with Python and a virtual environment. The ready-made apps (no Python needed) are on the [Releases page](https://github.com/depaolaluigi123/TI-Nspire-Python-Link/releases); the full documentation is at https://github.com/depaolaluigi123/TI-Nspire-Python-Link .

## Contents of the folder

- `main.py`, `link/`: the program
- `requirements.txt`: Python libraries needed
- `launch.sh`: creates the virtual environment, installs the libraries from PyPI and starts the program
- `launch-offline-libraries.sh`: the same, but installing from `offline/libraries/` without PyPI
- `offline/libraries/`: empty folder for the offline libraries
- `offline/README-OFFLINE.md`: how to download and keep the offline libraries up to date
- `69-ti-nspire-python-link.rules`: udev rule for Linux
- `LICENSE`

## Requirements

- **Python** 3.7 or newer
- **tkinter** (graphical interface)
- **libusb** (system library for USB access)
- Optional: **ffmpeg** (only to record the live view); **wl-clipboard** or **xclip** (only for the clipboard on Linux, e.g. Wayland without X11 support)

**Linux (Debian / Ubuntu / Mint)**
```bash
sudo apt-get update
sudo apt-get install python3-venv python3-pip python3-tk libusb-1.0-0-dev
# optional: recording
sudo apt-get install ffmpeg
```

**macOS**
- A Python 3 with Tk: the installer from python.org includes it; with Homebrew Python also run `brew install python-tk`.
- libusb: `brew install libusb`
- Optional, recording: `brew install ffmpeg`

## Make the calculator recognised

**Linux.** You need a udev rule to access the calculator without root privileges. The file `69-ti-nspire-python-link.rules` is in this folder:

```bash
sudo cp 69-ti-nspire-python-link.rules /etc/udev/rules.d/
sudo udevadm control --reload-rules
sudo udevadm trigger
```

Then unplug and replug the calculator. The file contains these lines:

```
# TI-Nspire
SUBSYSTEM=="usb", ATTR{idVendor}=="0451", ATTR{idProduct}=="e012", ENV{ID_PDA}="1"
# TI-Nspire CX II
SUBSYSTEM=="usb", ATTR{idVendor}=="0451", ATTR{idProduct}=="e022", ENV{ID_PDA}="1"
```

The file name must stay numbered below `70`, so that it runs before systemd's `70-uaccess.rules`, which grants USB access to the logged-in user for PDA-tagged devices.

**macOS.** No permissions or udev rule are needed: only libusb must be installed (see above).

## Create the virtual environment (manual)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

The launch scripts below do all this automatically, in the `.venv` folder.

## Start the program

**`./launch.sh`** creates `.venv` if missing, installs or updates the libraries from PyPI (internet needed) and starts the program.

**`./launch-offline-libraries.sh`** installs only from `offline/libraries/`, without PyPI. That folder is empty in this archive: download the libraries once, from this folder, with

```bash
pip download -r requirements.txt -d offline/libraries
```

This needs internet once. Use the same operating system and Python version that will run the program, because some packages are platform-specific. If the folder is empty but the libraries are already in `.venv`, the program starts anyway; otherwise the script stops with an error.

If the scripts are not executable after extracting (`Permission denied`), run `chmod +x launch.sh launch-offline-libraries.sh`, or start them with `bash launch.sh`.

## Troubleshooting

| Problem | Suggested fix |
|---|---|
| `No module named 'usb'` | Activate the virtual environment and run `pip install -r requirements.txt` |
| Permission denied / no devices found (Linux) | Install the udev rule (see above), reload udev, replug the calculator; log out and back in if it still fails |
| `No module named '_tkinter'` / tkinter missing | Install `python3-tk` (Linux) or `python-tk` with Homebrew (macOS) |
| macOS Apple Silicon: `No backend available` | If libusb was installed by Homebrew in `/opt/homebrew/lib` and is not found, try `export DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib` before launching |
| Recording not available | Install `ffmpeg` |
| Clipboard copy not available on Wayland | Install `wl-clipboard` |

## License

GPL-3.0, see `LICENSE`.

</details>

<details>
<summary><b>IT Italiano</b></summary>

# TI-Nspire Python Link (versione Python)

**TI-Nspire Python Link** è un'applicazione desktop gratuita per gestire i file delle calcolatrici grafiche **TI-Nspire** via USB: permette di esplorare la memoria della calcolatrice, trasferire file e cartelle da e verso il computer, fare screenshot e consultare le informazioni del dispositivo.

Questa cartella contiene il programma da avviare dal codice sorgente con Python e un ambiente virtuale. Le app già pronte (senza bisogno di Python) sono nella [pagina delle Release](https://github.com/depaolaluigi123/TI-Nspire-Python-Link/releases); la documentazione completa è su https://github.com/depaolaluigi123/TI-Nspire-Python-Link .

## Contenuto della cartella

- `main.py`, `link/`: il programma
- `requirements.txt`: librerie Python necessarie
- `launch.sh`: crea l'ambiente virtuale, installa le librerie da PyPI e avvia il programma
- `launch-offline-libraries.sh`: lo stesso, ma installando da `offline/libraries/` senza PyPI
- `offline/libraries/`: cartella vuota per le librerie offline
- `offline/README-OFFLINE.md`: come scaricare e tenere aggiornate le librerie offline
- `69-ti-nspire-python-link.rules`: regola udev per Linux
- `LICENSE`

## Requisiti

- **Python** 3.7 o successivo
- **tkinter** (interfaccia grafica)
- **libusb** (libreria di sistema per l'accesso USB)
- Facoltativi: **ffmpeg** (solo per registrare la diretta); **wl-clipboard** o **xclip** (solo per gli appunti su Linux, ad esempio Wayland senza supporto X11)

**Linux (Debian / Ubuntu / Mint)**
```bash
sudo apt-get update
sudo apt-get install python3-venv python3-pip python3-tk libusb-1.0-0-dev
# facoltativo: registrazione
sudo apt-get install ffmpeg
```

**macOS**
- Un Python 3 con Tk: l'installer di python.org lo include; con il Python di Homebrew esegui anche `brew install python-tk`.
- libusb: `brew install libusb`
- Facoltativo, registrazione: `brew install ffmpeg`

## Far riconoscere la calcolatrice

**Linux.** Serve una regola udev per accedere alla calcolatrice senza privilegi di root. Il file `69-ti-nspire-python-link.rules` è in questa cartella:

```bash
sudo cp 69-ti-nspire-python-link.rules /etc/udev/rules.d/
sudo udevadm control --reload-rules
sudo udevadm trigger
```

Poi scollega e ricollega la calcolatrice. Il file contiene queste righe:

```
# TI-Nspire
SUBSYSTEM=="usb", ATTR{idVendor}=="0451", ATTR{idProduct}=="e012", ENV{ID_PDA}="1"
# TI-Nspire CX II
SUBSYSTEM=="usb", ATTR{idVendor}=="0451", ATTR{idProduct}=="e022", ENV{ID_PDA}="1"
```

Il nome del file deve restare numerato sotto `70`, così viene eseguito prima di `70-uaccess.rules` di systemd, che concede l'accesso USB all'utente collegato per i dispositivi con tag PDA.

**macOS.** Non servono permessi né regole udev: basta che libusb sia installata (vedi sopra).

## Creare l'ambiente virtuale (manualmente)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

Gli script di avvio qui sotto fanno tutto questo in automatico, nella cartella `.venv`.

## Avviare il programma

**`./launch.sh`** crea `.venv` se manca, installa o aggiorna le librerie da PyPI (serve internet) e avvia il programma.

**`./launch-offline-libraries.sh`** installa solo da `offline/libraries/`, senza PyPI. In questo archivio la cartella è vuota: scarica le librerie una volta, da questa cartella, con

```bash
pip download -r requirements.txt -d offline/libraries
```

Serve internet una sola volta. Usa lo stesso sistema operativo e la stessa versione di Python con cui eseguirai il programma, perché alcuni pacchetti dipendono dalla piattaforma. Se la cartella è vuota ma le librerie sono già in `.venv`, il programma parte comunque; altrimenti lo script si ferma con un errore.

Se dopo l'estrazione gli script non sono eseguibili (`Permission denied`), esegui `chmod +x launch.sh launch-offline-libraries.sh`, oppure avviali con `bash launch.sh`.

## Risoluzione problemi

| Problema | Soluzione suggerita |
|---|---|
| `No module named 'usb'` | Attiva l'ambiente virtuale ed esegui `pip install -r requirements.txt` |
| Permission denied / nessun dispositivo trovato (Linux) | Installa la regola udev (vedi sopra), ricarica udev, ricollega la calcolatrice; se non basta, esci e rientra nella sessione |
| `No module named '_tkinter'` / tkinter mancante | Installa `python3-tk` (Linux) oppure `python-tk` con Homebrew (macOS) |
| macOS Apple Silicon: `No backend available` | Se libusb è stata installata da Homebrew in `/opt/homebrew/lib` e non viene trovata, prova `export DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib` prima di avviare |
| Registrazione non disponibile | Installa `ffmpeg` |
| Copia negli appunti non disponibile su Wayland | Installa `wl-clipboard` |

## Licenza

GPL-3.0, vedi `LICENSE`.

</details>
