def to_tally_xml_stub(tender_id: str, supplier: str, total_amount: float, currency: str = "KWD") -> str:
    return (
        f"<ENVELOPE><HEADER><TALLYREQUEST>Import Data</TALLYREQUEST></HEADER>"
        f"<BODY><VOUCHER VCHTYPE='Purchase Order'><VOUCHERNUMBER>{tender_id}</VOUCHERNUMBER>"
        f"<PARTYLEDGERNAME>{supplier}</PARTYLEDGERNAME><AMOUNT>{round(float(total_amount), 3)} {currency}</AMOUNT>"
        f"</VOUCHER></BODY></ENVELOPE>"
    )
