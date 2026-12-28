<details open>
<summary><b>EN English</b></summary>

# Offline library maintenance guide

This guide explains how to **download and keep up to date** the Python packages stored in `offline/libraries/`.

Those files are used by `launch-offline-libraries.sh` to install dependencies without PyPI. When the project maintainer updates `requirements.txt`, refresh your local copy of the libraries as described below.

## Folder layout

```
offline/
├── README-OFFLINE.md
└── libraries/          ← put downloaded libraries here (.whl files)
    ├── copykitten-2.1.0-cp38-abi3-manylinux_2_17_x86_64.manylinux2014_x86_64.whl
    ├── pillow-13.0.0-cp311-cp311-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl
    ├── pyusb-1.3.1-py3-none-any.whl
    └── tkinterdnd2-0.5.0-py3-none-any.whl
```

Files must sit **directly** in `offline/libraries/`, not in nested subfolders.

## Prerequisites

- Internet access (only needed on the machine where you run `pip download`)
- Python and `pip` installed
- Use the **same Python version** as the environment where the app will run (e.g. 3.11)

Run all commands below from the **project root**.

## Initial download

Download every dependency listed in `requirements.txt`, including transitive ones:

```bash
pip download -r requirements.txt -d offline/libraries
```

Check the result:

```bash
ls -1 offline/libraries/
```

You should see at least one file per direct dependency in `requirements.txt`.

## When requirements change

`requirements.txt` is maintained by the **project maintainer** (for example after you pull a new version from GitHub). You do not need to edit that file yourself.

If dependencies have changed, remove the old libraries and download the new ones:

```bash
rm -f offline/libraries/*
pip download -r requirements.txt -d offline/libraries
```

Then recreate the virtual environment and run the app:

```bash
rm -rf .venv
./launch-offline-libraries.sh
```

If the application starts without errors, your offline libraries match the current project requirements.

## Troubleshooting downloads

| Problem | Likely cause | What to do |
|---------|--------------|------------|
| Empty `offline/libraries/` after download | Wrong working directory or failed command | Run from project root; check `pip` errors |
| Extra library files after an update | Old libraries not removed | Delete `offline/libraries/*` and run `pip download` again |
| App works online (`launch.sh`) but not offline | `offline/libraries/` out of sync with the repo | Pull the latest project files, then refresh the libraries (see above) |

## Related files

| File | Role |
|------|------|
| `requirements.txt` | Dependency list defined by the project maintainer |
| `offline/libraries/` | Local cache installed by the launch script |
| `launch-offline-libraries.sh` | Installs from `offline/libraries/` and runs the app |
| `launch.sh` | Online install from PyPI (does not update `offline/libraries/`) |

</details>

<details>
<summary><b>IT Italiano</b></summary>

# Guida alla manutenzione delle librerie offline

Questa guida spiega come **scaricare e tenere aggiornati** i pacchetti Python salvati in `offline/libraries/`.

Quei file sono usati da `launch-offline-libraries.sh` per installare le dipendenze senza PyPI. Quando il maintainer del progetto aggiorna `requirements.txt`, aggiorna anche la copia locale delle librerie come descritto di seguito.

## Struttura delle cartelle

```
offline/
├── README-OFFLINE.md
└── libraries/          ← metti qui le librerie scaricate (file .whl)
    ├── copykitten-2.1.0-cp38-abi3-manylinux_2_17_x86_64.manylinux2014_x86_64.whl
    ├── pillow-13.0.0-cp311-cp311-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl
    ├── pyusb-1.3.1-py3-none-any.whl
    └── tkinterdnd2-0.5.0-py3-none-any.whl
```

I file devono stare **direttamente** in `offline/libraries/`, non in sottocartelle aggiuntive.

## Prerequisiti

- Accesso a internet (solo sulla macchina dove esegui `pip download`)
- Python e `pip` installati
- Usa la **stessa versione di Python** dell'ambiente in cui eseguirai l'app (es. 3.11)

Esegui tutti i comandi seguenti dalla **root del progetto**.

## Download iniziale

Scarica ogni dipendenza elencata in `requirements.txt`, incluse quelle transitive:

```bash
pip download -r requirements.txt -d offline/libraries
```

Controlla il risultato:

```bash
ls -1 offline/libraries/
```

Dovresti vedere almeno un file per ogni dipendenza diretta in `requirements.txt`.

## Quando cambiano i requisiti

`requirements.txt` è gestito dal **maintainer del progetto** (ad esempio dopo aver scaricato una nuova versione da GitHub). Non devi modificare quel file tu.

Se le dipendenze sono cambiate, rimuovi le librerie vecchie e scarica quelle nuove:

```bash
rm -f offline/libraries/*
pip download -r requirements.txt -d offline/libraries
```

Poi ricrea l'ambiente virtuale e avvia l'applicazione:

```bash
rm -rf .venv
./launch-offline-libraries.sh
```

Se l'applicazione parte senza errori, le librerie offline corrispondono ai requisiti attuali del progetto.

## Risoluzione problemi nel download

| Problema | Causa probabile | Cosa fare |
|----------|-----------------|-----------|
| `offline/libraries/` vuota dopo il download | Directory di lavoro errata o comando fallito | Esegui i comandi dalla root del progetto; controlla gli errori di `pip` |
| Librerie in eccesso dopo un aggiornamento | Librerie vecchie non rimosse | Elimina `offline/libraries/*` ed esegui di nuovo `pip download` |
| L'app funziona online (`launch.sh`) ma non offline | `offline/libraries/` non allineata al repo | Scarica l'ultima versione del progetto, poi aggiorna le librerie (vedi sopra) |

## File correlati

| File | Ruolo |
|------|-------|
| `requirements.txt` | Elenco dipendenze definito dal maintainer del progetto |
| `offline/libraries/` | Cache locale installata dallo script di avvio |
| `launch-offline-libraries.sh` | Installa da `offline/libraries/` e avvia l'app |
| `launch.sh` | Installazione online da PyPI (non aggiorna `offline/libraries/`) |

</details>
