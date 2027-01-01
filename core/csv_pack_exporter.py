from pathlib import Path
import pandas as pd

def export_result_csvs(result: dict, out_dir: str = "exports/csv_pack") -> list[Path]:
    root = Path(out_dir)
    root.mkdir(parents=True, exist_ok=True)
    written = []
    for key in ("matches", "evaluated", "benchmarks", "playbook"):
        df = result.get(key)
        if isinstance(df, pd.DataFrame) and not df.empty:
            p = root / f"{key}.csv"
            df.to_csv(p, index=False)
            written.append(p)
    return written
