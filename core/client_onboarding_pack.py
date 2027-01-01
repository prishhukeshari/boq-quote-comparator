def build_onboarding_checklist(client_name: str, currency: str = "KWD", sender_name: str = "Priyansh") -> list[str]:
    return [
        f"Collect 2 archived BOQs + supplier quote sheets from {client_name}",
        "Confirm unit aliases (KG/MT, M/CM, NOS/PCS) and spec standards (ASTM/IEC/BS)",
        f"Set base currency ({currency}) and approval stages (Procurement -> Manager -> Finance)",
        "Deliver 4-sheet sample report + negotiation playbook & run 14-day pilot review",
        f"Assign owner: {sender_name}",
    ]
