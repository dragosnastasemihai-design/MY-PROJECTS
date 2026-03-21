# Mass France Invoice Upload

A standalone Python/Tkinter application that reads SAP FI table exports and generates **Factur-X** (EN 16931 minimum profile) XML files for French e-invoicing compliance.

---

## Features

| Feature | Details |
|---|---|
| **Authentication** | Login system with hashed passwords and role-based access |
| **User Roles** | Admin, Power User, Read-Only |
| **Data Editing** | Power Users can edit invoice data before processing |
| **SAP Integration** | Reads BKPF, BSEG, BSET, LFA1, KNA1, T001, T007A CSV exports |
| **Filtering** | By invoice number, VAT reg, company code, date range |
| **XML Generation** | Factur-X minimum profile (EN 16931) |
| **Audit Logging** | SOX-compliant audit trail |
| **Export** | Status report as CSV |

---

## Quick Start

### Run from source (any platform)

```bash
pip install pandas openpyxl
python mass_france_invoice_upload.py
```

### Build Windows EXE (Windows only)

```cmd
.\build_complete.bat
```

The executable will be created at `dist\MassFranceInvoiceUpload.exe`.

---

## Default Credentials

> **Change these before deploying to production.**

| Username | Password  | Role      |
|----------|-----------|-----------|
| Admin    | password  | Admin     |
| user     | user123   | Read-Only |

---

## Required SAP CSV Files

Place the following CSV files (exported from SAP SE16N) in a single folder:

| File | SAP Table | Description |
|------|-----------|-------------|
| `BKPF.csv` | BKPF | Accounting Document Header |
| `BSEG.csv` | BSEG | Accounting Document Segment |
| `BSET.csv` | BSET | Tax Data Document Segment |
| `LFA1.csv` | LFA1 | Vendor Master |
| `KNA1.csv` | KNA1 | Customer Master |
| `T001.csv` | T001 | Company Codes |
| `T007A.csv` | T007A | Tax Keys |

Use **Tools → Generate Sample Data** to create test files.

---

## Workflow

1. Log in with your credentials.
2. **File → Open Folder** (or Browse) – select the folder containing SAP CSV exports.
3. Apply optional filters (invoice number, VAT, company code, date range).
4. Click **Process Invoices** (or `F10`).
5. Factur-X XML files are saved to `factur_x_output/` inside the selected folder.
6. **Export CSV** to save the status report.

---

## User Roles & Permissions

### Admin
- Full access including user management, password resets, audit log.

### Power User
- Edit invoice data, process invoices, export.

### Read-Only
- View status, export results (no data modification).

---

## Menu Reference

| Menu | Item | Shortcut | Access |
|------|------|----------|--------|
| File | New Session | Ctrl+N | All |
| File | Open Folder | Ctrl+O | All |
| File | Export Status Report | Ctrl+E | All |
| Edit | Clear Filters | Ctrl+L | All |
| View | Refresh | F5 | All |
| Tools | Validate Data | F9 | All |
| Tools | Generate Sample Data | — | All |
| Data | Edit Invoice Data | Ctrl+D | Power User+ |
| Data | Process & Send Invoices | F10 | Power User+ |
| Users | User Administration | Ctrl+U | Admin |
| Users | View Audit Log | — | Admin |

---

## Build Prerequisites

- Windows 10/11
- Python 3.8+
- Internet access (for package installation)

---

## Technical Details

- **GUI**: Python Tkinter (built-in, no external dependencies for the UI)
- **Data processing**: pandas (optional, CSV reading uses stdlib `csv` module)
- **XML**: `xml.etree.ElementTree` + `xml.dom.minidom`
- **SAP connectivity**: pywin32 COM objects (optional, for automated export)
- **Packaging**: PyInstaller `--onefile --windowed`
