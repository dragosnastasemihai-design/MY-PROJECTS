"""
Mass France Invoice Upload - Standalone Application
Generates Factur-X compliant XML files for French e-invoicing.
Reads SAP FI data tables (BKPF, BSEG, BSET, LFA1, KNA1, T001, T007A).
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, simpledialog
import os
import csv
import hashlib
import hmac
import json
import logging
import datetime
import xml.etree.ElementTree as ET
from xml.dom import minidom

logging.basicConfig(level=logging.WARNING, format="%(levelname)s: %(message)s")

try:
    import pandas as pd
    PANDAS_AVAILABLE = True
except ImportError:
    PANDAS_AVAILABLE = False

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------
APP_TITLE = "Mass France Invoice Upload"
APP_VERSION = "1.0.0"

USERS_FILE = "users.json"
AUDIT_LOG_FILE = "audit_log.csv"

ROLES = ["Admin", "Power User", "Read-Only"]

SAP_TABLES = ["BKPF", "BSEG", "BSET", "LFA1", "KNA1", "T001", "T007A"]

FACTURX_NS = {
    "rsm": "urn:un:unece:uncefact:data:standard:CrossIndustryInvoice:100",
    "ram": "urn:un:unece:uncefact:data:standard:ReusableAggregateBusinessInformationEntity:100",
    "udt": "urn:un:unece:uncefact:data:standard:UnqualifiedDataType:100",
}


# ---------------------------------------------------------------------------
# Helper: password hashing  (PBKDF2-HMAC-SHA256 with per-user salt)
# ---------------------------------------------------------------------------
_PBKDF2_ITERATIONS = 260_000


def _hash(password: str, salt: bytes | None = None) -> str:
    """Return 'salt$hash' string using PBKDF2-HMAC-SHA256."""
    if salt is None:
        salt = os.urandom(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, _PBKDF2_ITERATIONS)
    return salt.hex() + "$" + dk.hex()


def _verify(password: str, stored: str) -> bool:
    """Constant-time verification of a PBKDF2-hashed password."""
    try:
        salt_hex, dk_hex = stored.split("$", 1)
        salt = bytes.fromhex(salt_hex)
    except (ValueError, AttributeError):
        return False
    expected = _hash(password, salt)
    return hmac.compare_digest(expected, stored)


DEFAULT_USERS = [
    {"username": "Admin", "password": _hash("password"), "role": "Admin"},
    {"username": "user",  "password": _hash("user123"),  "role": "Read-Only"},
]


# ---------------------------------------------------------------------------
# User / Auth management
# ---------------------------------------------------------------------------
class UserManager:
    def __init__(self):
        self.users: list[dict] = []
        self._load()

    def _load(self):
        if os.path.exists(USERS_FILE):
            try:
                with open(USERS_FILE, "r", encoding="utf-8") as f:
                    self.users = json.load(f)
                return
            except (json.JSONDecodeError, OSError):
                pass
        self.users = list(DEFAULT_USERS)
        self._save()

    def _save(self):
        with open(USERS_FILE, "w", encoding="utf-8") as f:
            json.dump(self.users, f, indent=2)

    def authenticate(self, username: str, password: str):
        for u in self.users:
            if u["username"] == username and _verify(password, u["password"]):
                return u
        return None

    def get_all(self) -> list[dict]:
        return [dict(u) for u in self.users]

    def add_user(self, username: str, password: str, role: str):
        if any(u["username"] == username for u in self.users):
            raise ValueError(f"User '{username}' already exists.")
        self.users.append({"username": username, "password": _hash(password), "role": role})
        self._save()

    def delete_user(self, username: str):
        self.users = [u for u in self.users if u["username"] != username]
        self._save()

    def change_password(self, username: str, new_password: str):
        for u in self.users:
            if u["username"] == username:
                u["password"] = _hash(new_password)
                self._save()
                return
        raise ValueError(f"User '{username}' not found.")

    def change_role(self, username: str, role: str):
        for u in self.users:
            if u["username"] == username:
                u["role"] = role
                self._save()
                return
        raise ValueError(f"User '{username}' not found.")


# ---------------------------------------------------------------------------
# Audit logging
# ---------------------------------------------------------------------------
class AuditLogger:
    def log(self, username: str, action: str, detail: str = ""):
        timestamp = datetime.datetime.now().isoformat(timespec="seconds")
        row = [timestamp, username, action, detail]
        write_header = not os.path.exists(AUDIT_LOG_FILE)
        with open(AUDIT_LOG_FILE, "a", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            if write_header:
                w.writerow(["Timestamp", "Username", "Action", "Detail"])
            w.writerow(row)

    def read(self) -> list[list[str]]:
        if not os.path.exists(AUDIT_LOG_FILE):
            return []
        with open(AUDIT_LOG_FILE, "r", newline="", encoding="utf-8") as f:
            return list(csv.reader(f))


# ---------------------------------------------------------------------------
# Factur-X XML generation
# ---------------------------------------------------------------------------
def _sub(parent, tag, text=None, attrib=None):
    el = ET.SubElement(parent, tag, attrib or {})
    if text is not None:
        el.text = text
    return el


def generate_facturx_xml(invoice: dict) -> str:
    """Generate a minimal Factur-X (EN 16931) XML string for one invoice."""
    RSM = FACTURX_NS["rsm"]
    RAM = FACTURX_NS["ram"]
    UDT = FACTURX_NS["udt"]

    for prefix, uri in FACTURX_NS.items():
        ET.register_namespace(prefix, uri)

    root = ET.Element(f"{{{RSM}}}CrossIndustryInvoice")
    root.set("xmlns:rsm", RSM)
    root.set("xmlns:ram", RAM)
    root.set("xmlns:udt", UDT)

    # Exchange Document Context
    ctx = _sub(root, f"{{{RSM}}}ExchangedDocumentContext")
    param = _sub(ctx, f"{{{RAM}}}GuidelineSpecifiedDocumentContextParameter")
    _sub(param, f"{{{RAM}}}ID", "urn:factur-x.eu:1p0:minimum")

    # Exchange Document
    doc = _sub(root, f"{{{RSM}}}ExchangedDocument")
    _sub(doc, f"{{{RAM}}}ID", str(invoice.get("invoice_number", "")))
    _sub(doc, f"{{{RAM}}}TypeCode", "380")
    issue_date = _sub(doc, f"{{{RAM}}}IssueDateTime")
    dts = _sub(issue_date, f"{{{UDT}}}DateTimeString", invoice.get("invoice_date", ""), {"format": "102"})

    # Supply Chain Trade Transaction
    txn = _sub(root, f"{{{RSM}}}SupplyChainTradeTransaction")

    # Seller
    hdr = _sub(txn, f"{{{RAM}}}ApplicableHeaderTradeAgreement")
    seller = _sub(hdr, f"{{{RAM}}}SellerTradeParty")
    _sub(seller, f"{{{RAM}}}Name", invoice.get("company_name", ""))
    seller_tax = _sub(seller, f"{{{RAM}}}SpecifiedTaxRegistration")
    _sub(seller_tax, f"{{{RAM}}}ID", invoice.get("company_vat", ""), {"schemeID": "VA"})

    # Buyer
    buyer = _sub(hdr, f"{{{RAM}}}BuyerTradeParty")
    _sub(buyer, f"{{{RAM}}}Name", invoice.get("customer_name", ""))
    if invoice.get("customer_vat"):
        buyer_tax = _sub(buyer, f"{{{RAM}}}SpecifiedTaxRegistration")
        _sub(buyer_tax, f"{{{RAM}}}ID", invoice["customer_vat"], {"schemeID": "VA"})

    # Delivery
    delivery = _sub(txn, f"{{{RAM}}}ApplicableHeaderTradeDelivery")

    # Settlement
    settlement = _sub(txn, f"{{{RAM}}}ApplicableHeaderTradeSettlement")
    _sub(settlement, f"{{{RAM}}}InvoiceCurrencyCode", invoice.get("currency", "EUR"))

    # Tax summary
    tax = _sub(settlement, f"{{{RAM}}}ApplicableTradeTax")
    _sub(tax, f"{{{RAM}}}CalculatedAmount", str(invoice.get("tax_amount", "0.00")))
    _sub(tax, f"{{{RAM}}}TypeCode", "VAT")
    _sub(tax, f"{{{RAM}}}BasisAmount", str(invoice.get("net_amount", "0.00")))
    _sub(tax, f"{{{RAM}}}CategoryCode", invoice.get("tax_category", "S"))
    _sub(tax, f"{{{RAM}}}RateApplicablePercent", str(invoice.get("tax_rate", "20")))

    # Monetary summary
    summary = _sub(settlement, f"{{{RAM}}}SpecifiedTradeSettlementHeaderMonetarySummation")
    _sub(summary, f"{{{RAM}}}LineTotalAmount", str(invoice.get("net_amount", "0.00")))
    _sub(summary, f"{{{RAM}}}TaxBasisTotalAmount", str(invoice.get("net_amount", "0.00")))
    _sub(summary, f"{{{RAM}}}TaxTotalAmount", str(invoice.get("tax_amount", "0.00")),
         {"currencyID": invoice.get("currency", "EUR")})
    _sub(summary, f"{{{RAM}}}GrandTotalAmount", str(invoice.get("gross_amount", "0.00")))
    _sub(summary, f"{{{RAM}}}DuePayableAmount", str(invoice.get("gross_amount", "0.00")))

    xml_str = ET.tostring(root, encoding="unicode")
    return minidom.parseString(xml_str).toprettyxml(indent="  ")


# ---------------------------------------------------------------------------
# SAP data loader (CSV-based)
# ---------------------------------------------------------------------------
class SapDataLoader:
    def __init__(self, folder: str):
        self.folder = folder
        self.tables: dict[str, list[dict]] = {}

    def load(self) -> list[str]:
        missing = []
        for tbl in SAP_TABLES:
            path = os.path.join(self.folder, f"{tbl}.csv")
            if os.path.exists(path):
                self.tables[tbl] = self._read_csv(path)
            else:
                missing.append(tbl)
        return missing

    @staticmethod
    def _read_csv(path: str) -> list[dict]:
        rows = []
        with open(path, newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            for row in reader:
                rows.append(dict(row))
        return rows

    def build_invoices(self,
                       invoice_filter: str = "",
                       vat_filter: str = "",
                       company_filter: str = "",
                       date_from: str = "",
                       date_to: str = "") -> list[dict]:
        bkpf = self.tables.get("BKPF", [])
        bseg = self.tables.get("BSEG", [])
        bset = self.tables.get("BSET", [])
        lfa1 = {r.get("LIFNR", ""): r for r in self.tables.get("LFA1", [])}
        kna1 = {r.get("KUNNR", ""): r for r in self.tables.get("KNA1", [])}
        t001 = {r.get("BUKRS", ""): r for r in self.tables.get("T001", [])}

        invoices = []
        for doc in bkpf:
            blart = doc.get("BLART", "")
            if blart not in ("RE", "DR", "KR"):
                continue

            inv_no = doc.get("BELNR", "")
            bukrs = doc.get("BUKRS", "")
            budat = doc.get("BUDAT", "")

            if invoice_filter and invoice_filter not in inv_no:
                continue
            if company_filter and company_filter != bukrs:
                continue
            if date_from and budat < date_from:
                continue
            if date_to and budat > date_to:
                continue

            company = t001.get(bukrs, {})
            company_name = company.get("BUTXT", bukrs)
            company_vat = company.get("STCEG", "")

            if vat_filter and vat_filter not in company_vat:
                continue

            # Find partner from BSEG
            partner_name = ""
            partner_vat = ""
            net_amount = 0.0
            gross_amount = 0.0
            currency = doc.get("WAERS", "EUR")

            for seg in bseg:
                if seg.get("BELNR") == inv_no and seg.get("BUKRS") == bukrs:
                    lifnr = seg.get("LIFNR", "")
                    kunnr = seg.get("KUNNR", "")
                    if lifnr and lifnr in lfa1:
                        partner_name = lfa1[lifnr].get("NAME1", "")
                        partner_vat = lfa1[lifnr].get("STCEG", "")
                    elif kunnr and kunnr in kna1:
                        partner_name = kna1[kunnr].get("NAME1", "")
                        partner_vat = kna1[kunnr].get("STCEG", "")
                    try:
                        gross_amount += float(seg.get("WRBTR", 0))
                    except ValueError:
                        logging.warning("Invalid WRBTR value for %s/%s BUZEI=%s",
                                        bukrs, inv_no, seg.get("BUZEI", "?"))

            tax_amount = 0.0
            tax_rate = 20.0
            for tx in bset:
                if tx.get("BELNR") == inv_no and tx.get("BUKRS") == bukrs:
                    try:
                        tax_amount += float(tx.get("HWSTE", 0))
                        tax_rate = float(tx.get("KBETR", 20))
                    except ValueError:
                        logging.warning("Invalid tax data for %s/%s: HWSTE=%s KBETR=%s",
                                        bukrs, inv_no, tx.get("HWSTE"), tx.get("KBETR"))

            net_amount = gross_amount - tax_amount

            invoices.append({
                "invoice_number": inv_no,
                "invoice_date": budat,
                "company_name": company_name,
                "company_vat": company_vat,
                "customer_name": partner_name,
                "customer_vat": partner_vat,
                "currency": currency,
                "net_amount": round(net_amount, 2),
                "tax_amount": round(tax_amount, 2),
                "gross_amount": round(gross_amount, 2),
                "tax_rate": tax_rate,
                "tax_category": "S",
            })
        return invoices


# ---------------------------------------------------------------------------
# Sample data generator
# ---------------------------------------------------------------------------
def generate_sample_data(folder: str):
    os.makedirs(folder, exist_ok=True)

    samples = {
        "BKPF.csv": [
            "MANDT,BUKRS,BELNR,GJAHR,BLART,BUDAT,WAERS",
            "100,FR01,1800000001,2024,RE,20240115,EUR",
            "100,FR01,1800000002,2024,RE,20240120,EUR",
            "100,FR01,1800000003,2024,DR,20240125,EUR",
        ],
        "BSEG.csv": [
            "MANDT,BUKRS,BELNR,GJAHR,BUZEI,LIFNR,KUNNR,WRBTR",
            "100,FR01,1800000001,2024,001,VENDOR001,,1200.00",
            "100,FR01,1800000002,2024,001,VENDOR002,,2400.00",
            "100,FR01,1800000003,2024,001,,CUST001,960.00",
        ],
        "BSET.csv": [
            "MANDT,BUKRS,BELNR,GJAHR,BUZEI,KBETR,HWSTE",
            "100,FR01,1800000001,2024,001,20.00,200.00",
            "100,FR01,1800000002,2024,001,20.00,400.00",
            "100,FR01,1800000003,2024,001,20.00,160.00",
        ],
        "LFA1.csv": [
            "MANDT,LIFNR,NAME1,STCEG",
            "100,VENDOR001,Acme Fournitures SAS,FR12345678901",
            "100,VENDOR002,TechParts France SARL,FR98765432100",
        ],
        "KNA1.csv": [
            "MANDT,KUNNR,NAME1,STCEG",
            "100,CUST001,Client Français SA,FR11223344556",
        ],
        "T001.csv": [
            "MANDT,BUKRS,BUTXT,STCEG",
            "100,FR01,Garrett France SAS,FR55667788990",
        ],
        "T007A.csv": [
            "MANDT,KALSM,MWSKZ,TEXT1,MWART",
            "100,TAXFR,V1,TVA 20%,V",
            "100,TAXFR,V2,TVA 10%,V",
            "100,TAXFR,V3,TVA 5.5%,V",
        ],
    }

    for filename, lines in samples.items():
        with open(os.path.join(folder, filename), "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")


# ---------------------------------------------------------------------------
# Login dialog
# ---------------------------------------------------------------------------
class LoginDialog(tk.Toplevel):
    def __init__(self, parent, user_manager: UserManager):
        super().__init__(parent)
        self.user_manager = user_manager
        self.result = None
        self.title("Login")
        self.resizable(False, False)
        self.grab_set()

        pad = {"padx": 10, "pady": 5}
        tk.Label(self, text="Username:").grid(row=0, column=0, sticky="e", **pad)
        self._username = tk.Entry(self, width=25)
        self._username.grid(row=0, column=1, **pad)

        tk.Label(self, text="Password:").grid(row=1, column=0, sticky="e", **pad)
        self._password = tk.Entry(self, width=25, show="*")
        self._password.grid(row=1, column=1, **pad)

        btn_frame = tk.Frame(self)
        btn_frame.grid(row=2, column=0, columnspan=2, pady=10)
        tk.Button(btn_frame, text="Login", width=10, command=self._login).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Cancel", width=10, command=self.destroy).pack(side="left", padx=5)

        self._username.focus_set()
        self._password.bind("<Return>", lambda _: self._login())

        self.protocol("WM_DELETE_WINDOW", self.destroy)
        self.wait_window()

    def _login(self):
        user = self.user_manager.authenticate(
            self._username.get().strip(),
            self._password.get()
        )
        if user:
            self.result = user
            self.destroy()
        else:
            messagebox.showerror("Login Failed", "Invalid username or password.", parent=self)
            self._password.delete(0, tk.END)


# ---------------------------------------------------------------------------
# User Administration dialog
# ---------------------------------------------------------------------------
class UserAdminDialog(tk.Toplevel):
    def __init__(self, parent, user_manager: UserManager, audit: AuditLogger, current_user: str):
        super().__init__(parent)
        self.user_manager = user_manager
        self.audit = audit
        self.current_user = current_user
        self.title("User Administration")
        self.geometry("550x350")
        self.grab_set()
        self._build()
        self._refresh()
        self.wait_window()

    def _build(self):
        cols = ("Username", "Role")
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=10)
        for c in cols:
            self.tree.heading(c, text=c)
            self.tree.column(c, width=200)
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=5)
        for label, cmd in [
            ("Add User", self._add),
            ("Change Role", self._change_role),
            ("Reset Password", self._reset_pw),
            ("Delete User", self._delete),
        ]:
            tk.Button(btn_frame, text=label, command=cmd, width=14).pack(side="left", padx=4)

    def _refresh(self):
        self.tree.delete(*self.tree.get_children())
        for u in self.user_manager.get_all():
            self.tree.insert("", "end", values=(u["username"], u["role"]))

    def _selected_username(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Selection", "Please select a user.", parent=self)
            return None
        return self.tree.item(sel[0])["values"][0]

    def _add(self):
        uname = simpledialog.askstring("Add User", "Username:", parent=self)
        if not uname:
            return
        pw = simpledialog.askstring("Add User", "Password:", parent=self, show="*")
        if not pw:
            return
        role = simpledialog.askstring("Add User", f"Role ({'/'.join(ROLES)}):", parent=self)
        if role not in ROLES:
            messagebox.showerror("Error", f"Invalid role. Choose from: {', '.join(ROLES)}", parent=self)
            return
        try:
            self.user_manager.add_user(uname, pw, role)
            self.audit.log(self.current_user, "ADD_USER", uname)
            self._refresh()
        except ValueError as e:
            messagebox.showerror("Error", str(e), parent=self)

    def _change_role(self):
        uname = self._selected_username()
        if not uname:
            return
        role = simpledialog.askstring("Change Role", f"New role ({'/'.join(ROLES)}):", parent=self)
        if role not in ROLES:
            messagebox.showerror("Error", f"Invalid role.", parent=self)
            return
        self.user_manager.change_role(uname, role)
        self.audit.log(self.current_user, "CHANGE_ROLE", f"{uname} -> {role}")
        self._refresh()

    def _reset_pw(self):
        uname = self._selected_username()
        if not uname:
            return
        pw = simpledialog.askstring("Reset Password", "New password:", parent=self, show="*")
        if not pw:
            return
        self.user_manager.change_password(uname, pw)
        self.audit.log(self.current_user, "RESET_PASSWORD", uname)
        messagebox.showinfo("Done", f"Password reset for {uname}.", parent=self)

    def _delete(self):
        uname = self._selected_username()
        if not uname:
            return
        if uname == self.current_user:
            messagebox.showerror("Error", "Cannot delete your own account.", parent=self)
            return
        if messagebox.askyesno("Confirm", f"Delete user '{uname}'?", parent=self):
            self.user_manager.delete_user(uname)
            self.audit.log(self.current_user, "DELETE_USER", uname)
            self._refresh()


# ---------------------------------------------------------------------------
# Data Editor dialog
# ---------------------------------------------------------------------------
class DataEditorDialog(tk.Toplevel):
    def __init__(self, parent, invoices: list[dict], on_save):
        super().__init__(parent)
        self.invoices = [dict(inv) for inv in invoices]
        self.on_save = on_save
        self.title("Edit Invoice Data")
        self.geometry("900x500")
        self.grab_set()
        self._build()
        self.wait_window()

    def _build(self):
        cols = list(self.invoices[0].keys()) if self.invoices else []
        self.tree = ttk.Treeview(self, columns=cols, show="headings")
        for c in cols:
            self.tree.heading(c, text=c)
            self.tree.column(c, width=max(80, len(c) * 9))
        for inv in self.invoices:
            self.tree.insert("", "end", values=list(inv.values()))

        vsb = ttk.Scrollbar(self, orient="vertical", command=self.tree.yview)
        hsb = ttk.Scrollbar(self, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

        self.tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        btn_frame = tk.Frame(self)
        btn_frame.grid(row=2, column=0, columnspan=2, pady=5)
        tk.Button(btn_frame, text="Save", command=self._save, width=12).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Close", command=self.destroy, width=12).pack(side="left", padx=5)

    def _save(self):
        self.on_save(self.invoices)
        self.destroy()


# ---------------------------------------------------------------------------
# Main Application Window
# ---------------------------------------------------------------------------
class MassFranceInvoiceApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.geometry("1100x750")
        self.minsize(800, 600)

        self.user_manager = UserManager()
        self.audit = AuditLogger()
        self.current_user: dict | None = None
        self.data_folder: str = ""
        self.invoices: list[dict] = []
        self.status_rows: list[dict] = []

        self._login()
        if not self.current_user:
            self.destroy()
            return

        self._build_menu()
        self._build_toolbar()
        self._build_filter_frame()
        self._build_status_table()
        self._build_statusbar()

        self.audit.log(self.current_user["username"], "LOGIN")

    # ------------------------------------------------------------------
    # Login
    # ------------------------------------------------------------------
    def _login(self):
        dlg = LoginDialog(self, self.user_manager)
        self.current_user = dlg.result

    # ------------------------------------------------------------------
    # UI helpers
    # ------------------------------------------------------------------
    def _is_admin(self) -> bool:
        return self.current_user and self.current_user["role"] == "Admin"

    def _is_power_or_admin(self) -> bool:
        return self.current_user and self.current_user["role"] in ("Admin", "Power User")

    # ------------------------------------------------------------------
    # Menu
    # ------------------------------------------------------------------
    def _build_menu(self):
        menubar = tk.Menu(self)

        # File
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="New Session",       accelerator="Ctrl+N", command=self._new_session)
        file_menu.add_command(label="Open Folder",       accelerator="Ctrl+O", command=self._open_folder)
        file_menu.add_command(label="Export Status Report", accelerator="Ctrl+E", command=self._export_csv)
        file_menu.add_separator()
        file_menu.add_command(label="Exit",              accelerator="Ctrl+Q", command=self.quit)
        menubar.add_cascade(label="File", menu=file_menu)

        # Edit
        edit_menu = tk.Menu(menubar, tearoff=0)
        edit_menu.add_command(label="Clear Filters", accelerator="Ctrl+L", command=self._clear_filters)
        edit_menu.add_command(label="Clear Status",  accelerator="Ctrl+R", command=self._clear_status)
        menubar.add_cascade(label="Edit", menu=edit_menu)

        # View
        self._show_toolbar = tk.BooleanVar(value=True)
        self._show_statusbar = tk.BooleanVar(value=True)
        view_menu = tk.Menu(menubar, tearoff=0)
        view_menu.add_command(label="Refresh", accelerator="F5", command=self._refresh_view)
        view_menu.add_checkbutton(label="Show Toolbar",    variable=self._show_toolbar,   command=self._toggle_toolbar)
        view_menu.add_checkbutton(label="Show Status Bar", variable=self._show_statusbar, command=self._toggle_statusbar)
        menubar.add_cascade(label="View", menu=view_menu)

        # Tools
        tools_menu = tk.Menu(menubar, tearoff=0)
        tools_menu.add_command(label="Validate Data",       accelerator="F9",  command=self._validate_data)
        tools_menu.add_command(label="Generate Sample Data",                   command=self._gen_sample_data)
        tools_menu.add_command(label="SAP Connection Test",                    command=self._sap_test)
        menubar.add_cascade(label="Tools", menu=tools_menu)

        # Data (power users / admins)
        data_menu = tk.Menu(menubar, tearoff=0)
        data_menu.add_command(label="Edit Invoice Data",       accelerator="Ctrl+D", command=self._edit_data)
        data_menu.add_command(label="Save Data Changes",       accelerator="Ctrl+S", command=self._save_data)
        data_menu.add_command(label="Process & Send Invoices", accelerator="F10",    command=self._process_invoices)
        menubar.add_cascade(label="Data", menu=data_menu)

        # Users (admin only)
        users_menu = tk.Menu(menubar, tearoff=0)
        users_menu.add_command(label="User Administration", accelerator="Ctrl+U", command=self._user_admin)
        users_menu.add_command(label="Change Password",                          command=self._change_password)
        users_menu.add_command(label="View Audit Log",                           command=self._view_audit)
        menubar.add_cascade(label="Users", menu=users_menu)

        # Help
        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="User Manual", accelerator="F1", command=self._show_manual)
        help_menu.add_command(label="About",                        command=self._show_about)
        menubar.add_cascade(label="Help", menu=help_menu)

        self.config(menu=menubar)

        # Keyboard shortcuts
        self.bind("<Control-n>", lambda _: self._new_session())
        self.bind("<Control-o>", lambda _: self._open_folder())
        self.bind("<Control-e>", lambda _: self._export_csv())
        self.bind("<Control-q>", lambda _: self.quit())
        self.bind("<Control-l>", lambda _: self._clear_filters())
        self.bind("<Control-r>", lambda _: self._clear_status())
        self.bind("<F5>",        lambda _: self._refresh_view())
        self.bind("<F9>",        lambda _: self._validate_data())
        self.bind("<F10>",       lambda _: self._process_invoices())
        self.bind("<Control-d>", lambda _: self._edit_data())
        self.bind("<Control-s>", lambda _: self._save_data())
        self.bind("<Control-u>", lambda _: self._user_admin())
        self.bind("<F1>",        lambda _: self._show_manual())

    # ------------------------------------------------------------------
    # Toolbar
    # ------------------------------------------------------------------
    def _build_toolbar(self):
        self._toolbar = tk.Frame(self, bd=1, relief="raised")
        self._toolbar.pack(side="top", fill="x")

        buttons = [
            ("New",     self._new_session),
            ("Open",    self._open_folder),
            ("Process", self._process_invoices),
            ("Export",  self._export_csv),
            ("Validate",self._validate_data),
        ]
        for label, cmd in buttons:
            tk.Button(self._toolbar, text=label, command=cmd, relief="flat", padx=6).pack(side="left", padx=2, pady=2)

        tk.Label(self._toolbar, text=f"  User: {self.current_user['username']}  |  Role: {self.current_user['role']}",
                 anchor="e").pack(side="right", padx=8)

    # ------------------------------------------------------------------
    # Filter frame
    # ------------------------------------------------------------------
    def _build_filter_frame(self):
        frame = tk.LabelFrame(self, text="Filters & Data Source", padx=8, pady=8)
        frame.pack(fill="x", padx=10, pady=4)

        # Row 0 - folder
        tk.Label(frame, text="Data Folder:").grid(row=0, column=0, sticky="e")
        self._folder_var = tk.StringVar()
        tk.Entry(frame, textvariable=self._folder_var, width=50).grid(row=0, column=1, columnspan=3, sticky="ew", padx=4)
        tk.Button(frame, text="Browse", command=self._open_folder).grid(row=0, column=4, padx=4)

        # Row 1 - filters
        labels = ["Invoice #:", "VAT Reg #:", "Company Code:", "Date From:", "Date To:"]
        self._filter_vars = [tk.StringVar() for _ in labels]
        for i, (lbl, var) in enumerate(zip(labels, self._filter_vars)):
            tk.Label(frame, text=lbl).grid(row=1, column=i * 2, sticky="e", padx=(8, 2))
            tk.Entry(frame, textvariable=var, width=14).grid(row=1, column=i * 2 + 1, sticky="ew", padx=2)

        frame.columnconfigure(1, weight=1)

        # Buttons
        btn_frame = tk.Frame(frame)
        btn_frame.grid(row=2, column=0, columnspan=10, pady=6)
        tk.Button(btn_frame, text="Process Invoices", command=self._process_invoices, bg="#0078D4", fg="white", width=18).pack(side="left", padx=6)
        tk.Button(btn_frame, text="Clear Filters",    command=self._clear_filters,    width=14).pack(side="left", padx=6)
        tk.Button(btn_frame, text="Export CSV",       command=self._export_csv,       width=14).pack(side="left", padx=6)

    # ------------------------------------------------------------------
    # Status table
    # ------------------------------------------------------------------
    def _build_status_table(self):
        frame = tk.LabelFrame(self, text="Processing Status", padx=4, pady=4)
        frame.pack(fill="both", expand=True, padx=10, pady=4)

        cols = ("Invoice #", "Date", "Company", "Customer", "Net Amount", "Tax", "Gross", "Status", "XML File")
        self._status_tree = ttk.Treeview(frame, columns=cols, show="headings")
        widths = [110, 90, 160, 160, 100, 80, 100, 90, 200]
        for col, w in zip(cols, widths):
            self._status_tree.heading(col, text=col)
            self._status_tree.column(col, width=w, minwidth=60)

        vsb = ttk.Scrollbar(frame, orient="vertical",   command=self._status_tree.yview)
        hsb = ttk.Scrollbar(frame, orient="horizontal", command=self._status_tree.xview)
        self._status_tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

        self._status_tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")
        frame.rowconfigure(0, weight=1)
        frame.columnconfigure(0, weight=1)

        self._status_tree.tag_configure("ok",    background="#d4edda")
        self._status_tree.tag_configure("error", background="#f8d7da")

    # ------------------------------------------------------------------
    # Status bar
    # ------------------------------------------------------------------
    def _build_statusbar(self):
        self._statusbar = tk.Label(self, text="Ready", anchor="w", relief="sunken", bd=1)
        self._statusbar.pack(side="bottom", fill="x")

    def _set_status(self, msg: str):
        self._statusbar.config(text=msg)
        self.update_idletasks()

    # ------------------------------------------------------------------
    # Menu / toolbar actions
    # ------------------------------------------------------------------
    def _new_session(self):
        self.invoices = []
        self.status_rows = []
        self._status_tree.delete(*self._status_tree.get_children())
        self._folder_var.set("")
        self._clear_filters()
        self._set_status("New session started.")

    def _open_folder(self):
        folder = filedialog.askdirectory(title="Select SAP Data Folder")
        if folder:
            self.data_folder = folder
            self._folder_var.set(folder)
            self._set_status(f"Folder selected: {folder}")

    def _clear_filters(self):
        for var in self._filter_vars:
            var.set("")

    def _clear_status(self):
        self._status_tree.delete(*self._status_tree.get_children())
        self.status_rows = []
        self._set_status("Status cleared.")

    def _refresh_view(self):
        self.update()
        self._set_status("View refreshed.")

    def _toggle_toolbar(self):
        if self._show_toolbar.get():
            self._toolbar.pack(side="top", fill="x")
        else:
            self._toolbar.pack_forget()

    def _toggle_statusbar(self):
        if self._show_statusbar.get():
            self._statusbar.pack(side="bottom", fill="x")
        else:
            self._statusbar.pack_forget()

    def _validate_data(self):
        if not self.data_folder:
            messagebox.showwarning("No Folder", "Please select a SAP data folder first.")
            return
        loader = SapDataLoader(self.data_folder)
        missing = loader.load()
        if missing:
            messagebox.showwarning("Missing Tables", f"Missing CSV files for: {', '.join(missing)}")
        else:
            messagebox.showinfo("Validation OK", "All required SAP table CSV files are present.")

    def _gen_sample_data(self):
        folder = filedialog.askdirectory(title="Select folder for sample data")
        if folder:
            generate_sample_data(folder)
            self.data_folder = folder
            self._folder_var.set(folder)
            messagebox.showinfo("Done", f"Sample SAP data created in:\n{folder}")
            self._set_status("Sample data generated.")

    def _sap_test(self):
        try:
            import win32com.client  # noqa: F401
            messagebox.showinfo("SAP Test", "pywin32 available. SAP GUI scripting ready.")
        except ImportError:
            messagebox.showwarning("SAP Test", "pywin32 not installed.\nSAP GUI scripting unavailable.\n(Run: pip install pywin32)")

    def _process_invoices(self):
        if not self.data_folder:
            messagebox.showwarning("No Folder", "Please select a SAP data folder first.")
            return
        self._set_status("Loading SAP data...")
        loader = SapDataLoader(self.data_folder)
        loader.load()

        inv_filter    = self._filter_vars[0].get().strip()
        vat_filter    = self._filter_vars[1].get().strip()
        company_filter= self._filter_vars[2].get().strip()
        date_from     = self._filter_vars[3].get().strip()
        date_to       = self._filter_vars[4].get().strip()

        self.invoices = loader.build_invoices(inv_filter, vat_filter, company_filter, date_from, date_to)

        if not self.invoices:
            messagebox.showinfo("No Data", "No invoices found matching the filters.")
            self._set_status("No invoices found.")
            return

        output_dir = os.path.join(self.data_folder, "factur_x_output")
        os.makedirs(output_dir, exist_ok=True)

        self._status_tree.delete(*self._status_tree.get_children())
        self.status_rows = []
        ok_count = err_count = 0

        for inv in self.invoices:
            try:
                xml_content = generate_facturx_xml(inv)
                filename = f"facturx_{inv['invoice_number']}.xml"
                filepath = os.path.join(output_dir, filename)
                with open(filepath, "w", encoding="utf-8") as f:
                    f.write(xml_content)
                status = "OK"
                tag = "ok"
                ok_count += 1
            except Exception as e:
                status = f"{type(e).__name__}: {e}"
                filename = ""
                filepath = ""
                tag = "error"
                err_count += 1

            row = (
                inv["invoice_number"],
                inv["invoice_date"],
                inv["company_name"],
                inv["customer_name"],
                f"{inv['net_amount']:.2f}",
                f"{inv['tax_amount']:.2f}",
                f"{inv['gross_amount']:.2f}",
                status,
                filepath,
            )
            self._status_tree.insert("", "end", values=row, tags=(tag,))
            self.status_rows.append(dict(zip(
                ["invoice_number", "date", "company", "customer", "net", "tax", "gross", "status", "xml_file"],
                row
            )))

        self.audit.log(self.current_user["username"], "PROCESS_INVOICES",
                       f"OK={ok_count} ERR={err_count} folder={self.data_folder}")
        self._set_status(f"Processing complete: {ok_count} OK, {err_count} errors. XML saved to: {output_dir}")

    def _export_csv(self):
        if not self.status_rows:
            messagebox.showinfo("No Data", "No status data to export.")
            return
        path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
            title="Export Status Report"
        )
        if not path:
            return
        with open(path, "w", newline="", encoding="utf-8") as f:
            if self.status_rows:
                w = csv.DictWriter(f, fieldnames=list(self.status_rows[0].keys()))
                w.writeheader()
                w.writerows(self.status_rows)
        self.audit.log(self.current_user["username"], "EXPORT_CSV", path)
        messagebox.showinfo("Exported", f"Status report saved to:\n{path}")

    def _edit_data(self):
        if not self._is_power_or_admin():
            messagebox.showwarning("Access Denied", "You do not have permission to edit data.")
            return
        if not self.invoices:
            messagebox.showinfo("No Data", "Process invoices first to load data.")
            return
        DataEditorDialog(self, self.invoices, self._on_data_saved)

    def _on_data_saved(self, updated: list[dict]):
        self.invoices = updated
        self._set_status("Invoice data updated.")

    def _save_data(self):
        if not self._is_power_or_admin():
            messagebox.showwarning("Access Denied", "You do not have permission to save data.")
            return
        if not self.invoices:
            messagebox.showinfo("No Data", "No invoice data to save.")
            return
        path = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
            title="Save Invoice Data"
        )
        if not path:
            return
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.invoices, f, indent=2)
        self.audit.log(self.current_user["username"], "SAVE_DATA", path)
        messagebox.showinfo("Saved", f"Invoice data saved to:\n{path}")

    def _user_admin(self):
        if not self._is_admin():
            messagebox.showwarning("Access Denied", "Admin access required.")
            return
        UserAdminDialog(self, self.user_manager, self.audit, self.current_user["username"])

    def _change_password(self):
        pw = simpledialog.askstring("Change Password", "New password:", show="*")
        if not pw:
            return
        self.user_manager.change_password(self.current_user["username"], pw)
        self.audit.log(self.current_user["username"], "CHANGE_PASSWORD")
        messagebox.showinfo("Done", "Password changed successfully.")

    def _view_audit(self):
        if not self._is_admin():
            messagebox.showwarning("Access Denied", "Admin access required.")
            return
        rows = self.audit.read()
        win = tk.Toplevel(self)
        win.title("Audit Log")
        win.geometry("700x400")
        cols = rows[0] if rows else ["Timestamp", "Username", "Action", "Detail"]
        tree = ttk.Treeview(win, columns=cols, show="headings")
        for c in cols:
            tree.heading(c, text=c)
            tree.column(c, width=150)
        for row in rows[1:]:
            tree.insert("", "end", values=row)
        tree.pack(fill="both", expand=True, padx=8, pady=8)

    def _show_manual(self):
        win = tk.Toplevel(self)
        win.title("User Manual")
        win.geometry("600x500")
        text = tk.Text(win, wrap="word", padx=10, pady=10)
        text.insert("1.0", MANUAL_TEXT)
        text.config(state="disabled")
        text.pack(fill="both", expand=True)

    def _show_about(self):
        messagebox.showinfo(
            "About",
            f"{APP_TITLE} v{APP_VERSION}\n\n"
            "Generates Factur-X compliant XML files\n"
            "for French e-invoicing from SAP FI data.\n\n"
            "Built with Python & Tkinter."
        )


# ---------------------------------------------------------------------------
# Help / manual text
# ---------------------------------------------------------------------------
MANUAL_TEXT = """\
MASS FRANCE INVOICE UPLOAD - USER MANUAL
==========================================

GETTING STARTED
1. Log in with your credentials.
2. Select your SAP data folder (File > Open Folder or Browse button).
3. Apply filters if needed (Invoice #, VAT, Company Code, Date range).
4. Click "Process Invoices" to generate Factur-X XML files.
5. Use "Export CSV" to save the status report.

ROLES
- Admin      : Full access including user management.
- Power User : Can edit invoice data before processing.
- Read-Only  : View and export only.

SAP TABLE CSV FILES REQUIRED
Place these CSV files in your data folder:
  BKPF.csv  - Accounting Document Header
  BSEG.csv  - Accounting Document Segment
  BSET.csv  - Tax Data Document Segment
  LFA1.csv  - Vendor Master
  KNA1.csv  - Customer Master
  T001.csv  - Company Codes
  T007A.csv - Tax Keys

OUTPUT
XML files are saved to a "factur_x_output" subfolder inside your data folder.

SAMPLE DATA
Use Tools > Generate Sample Data to create test CSV files.

DEFAULT CREDENTIALS (change in production!)
  Admin / password  (Admin role)
  user  / user123   (Read-Only role)
"""


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    app = MassFranceInvoiceApp()
    app.mainloop()
