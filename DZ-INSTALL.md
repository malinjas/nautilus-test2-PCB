# Nautilus DZ – Installation Guide
git submodule foreach --recursive git pull origin main

This guide describes how to install and configure **Nautilus DZ** for use with KiCad.

Nautilus DZ is used to generate and manage a SQLite database for KiCad’s native database library feature.  
Since KiCad accesses SQLite databases via ODBC, an additional ODBC driver must be installed during setup.

The process is straightforward on most operating systems.  
On macOS, no one is surprised, additional manual configuration is required.

---

# Linux Installation

## 1. Install Required Packages

### Arch Linux

```bash
sudo pacman -Syu sqlite unixodbc
sudo yay -Syu sqliteodbc   # Or use another AUR helper (paru, etc.)
```

### Debian and derivatives (including Ubuntu)

```bash
sudo apt-get install sqlite3 unixodbc libsqliteodbc
```

---

## 2. Download the DZ Binary

Download the latest **dz-backbone** release for Linux:

https://github.com/aris-space/kicad-nautilus-dz-backbone/releases/

Download the Linux binary and place it in:

```
<your-repo>/PCB/parts/bin
```

Make it executable if necessary:

```bash
chmod +x <filename>
```

Run it:

```bash
cd PCB/parts/bin
./<filename>
```

If it executes without errors, DZ is correctly installed.

Restart KiCad after setup.

---

# Windows Installation

## 1. Download the DZ Binary

Download the latest **dz-backbone** release for Windows:

https://github.com/aris-space/kicad-nautilus-dz-backbone/releases/

Download the Windows binary and place it in:

```
<your-repo>/PCB/parts/bin
```

---

## 2. Run the Binary

Open a terminal in your project root directory and navigate to the binary folder:

```bash
cd PCB/parts/bin
```

Execute the binary:

```bash
./<filename>.exe
```

Tip: Type the first few characters of the filename and press `TAB` to autocomplete.

If the program executes without errors, DZ is correctly installed.

---

## 3. Install the SQLite ODBC Driver

KiCad requires the SQLite ODBC driver to access the database.

Download the driver from:

http://www.ch-werner.de/sqliteodbc/

Download and run:

```
sqliteodbc_w64.exe
```

Complete the installation wizard.

After installation:

- Restart your computer  
- Restart KiCad  

DZ should now be fully operational.

---

# macOS Installation

On macOS, additional configuration is required to enable ODBC database support.  
Because macOS handles drivers and system libraries differently, setup involves a few extra steps.

So take a last sip out of your starbucks Iced Brown Sugar Oatmilk Shaken Espresso and start the installation.

---

## 1. Configure ODBC





Follow the detailed macOS setup instructions here:

https://cdwilson.dev/articles/kicad-database-libraries-on-macos/

This guide explains how to configure ODBC and database libraries correctly for KiCad on macOS.

For this you will need homebrew 

Install Homebrew from:

https://brew.sh/

Or run:

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```



## 2. Install Required Packages

```bash
brew install sqlite unixodbc sqliteodbc
```

---

## 3. Download the DZ Binary

Download the latest **dz-backbone** release for macOS:

https://github.com/aris-space/kicad-nautilus-dz-backbone/releases/

Download the macOS binary and place it in:

```
<your-repo>/PCB/parts/bin
```

Make it executable if necessary:

```bash
chmod +x <filename>
```

Run it:

```bash
cd PCB/parts/bin
./<filename>
```

---



---

# Troubleshooting

If Nautilus DZ does not work:

- Verify the binary is located in `PCB/parts/bin`
- Confirm the correct SQLite ODBC driver is installed
- Ensure KiCad has been restarted after installation
- Confirm ODBC is properly configured (especially on macOS)
```
