def make_invoice_key(vendor: str, invoice_no: str) -> str:
    return f"{str(vendor or '').strip().upper()}::{str(invoice_no or '').strip().upper()}"
