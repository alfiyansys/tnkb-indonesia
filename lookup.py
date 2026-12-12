#!/usr/bin/env python3
"""Lookup kota/kabupaten dari plat nomor Indonesia, dinamis dari dataplat.csv.

Contoh:
  python3 lookup.py "W 1111 NDU"
  python3 lookup.py "AD 9478 XT"
  python3 lookup.py W1968DZ

Tanpa argumen plat: membaca dari stdin (satu plat per baris).
Opsi: --csv PATH (default: dataplat.csv di samping skrip ini).
"""
import argparse
import csv
import re
import sys
from pathlib import Path


def parse_csv_text(text):
    rows = []
    reader = csv.reader(text.splitlines())
    header = next(reader, None)
    for row in reader:
        if len(row) < 4:
            row += [""] * (4 - len(row))
        kota, depan, belakang, keterangan = (c.strip() for c in row[:4])
        if not kota or not depan:
            continue
        rows.append({
            "kota": kota,
            "depan": depan.upper(),
            "belakang": belakang,
            "keterangan": keterangan,
        })
    return rows


def normalize_plate(raw):
    return re.sub(r"[^A-Z0-9]", "", (raw or "").upper())


def split_plate(raw):
    s = normalize_plate(raw)
    m = re.match(r"^([A-Z]{1,3})(\d*)([A-Z]*)$", s)
    if not m or not m.group(1):
        return None
    depan, angka, seri = m.groups()
    return {"depan": depan, "angka": angka, "seri": seri, "raw": s}


def token_letter(token):
    """Huruf kunci token: huruf pertama bila token diawali huruf,
    huruf terakhir bila token diawali '*' (sistem huruf-terakhir)."""
    t = token.strip().upper()
    if not t or t == "-*":
        return None, None
    m = re.search(r"[A-Z]", t)
    if not m:
        return None, None
    if t.startswith("*"):
        return "last", t.rstrip("*")[-1]
    return "first", m.group(0)


def match_row(row, seri):
    """Kembalikan (cocok, sistem, huruf_kunci) untuk satu baris CSV."""
    if not seri:
        return False, None, None
    for token in row["belakang"].split(","):
        system, letter = token_letter(token)
        if letter is None:
            continue
        if system == "first" and seri[0] == letter:
            return True, system, letter
        if system == "last" and seri[-1] == letter:
            return True, system, letter
    return False, None, None


def is_aggregate(row):
    ket = row["keterangan"].lower()
    return bool(re.search(r"\bprovinsi\b|\bpulau\b|^dki\b", ket))


def lookup(rows, raw):
    parsed = split_plate(raw)
    if not parsed:
        return {"parsed": None, "matches": [], "error": "Format plat tidak dikenali."}
    depan, seri = parsed["depan"], parsed["seri"]
    same_code = [r for r in rows if r["depan"] == depan]
    if not same_code:
        return {"parsed": parsed, "matches": [], "error": f"Kode depan {depan} tidak ada di dataplat.csv."}
    if not seri:
        return {"parsed": parsed, "matches": [],
                "error": f"Kode {depan} ada ({len(same_code)} kota/kabupaten), tapi seri huruf belakang belum diketik."}
    matches = []
    for row in same_code:
        ok, system, letter = match_row(row, seri)
        if ok:
            matches.append({**row, "system": system, "letter": letter})
    # Baris spesifik (kota/kabupaten) didahulukan atas baris agregat provinsi/pulau.
    matches.sort(key=lambda r: (is_aggregate(r), r["kota"]))
    return {"parsed": parsed, "matches": matches, "error": None if matches else "Tidak ada kota/kabupaten yang cocok dengan seri huruf tersebut."}


def format_result(result):
    parsed = result["parsed"]
    if not parsed:
        return result["error"]
    head = f"Plat: {parsed['depan']} {parsed['angka']} {parsed['seri']}".strip()
    lines = [head]
    if result["error"]:
        lines.append(result["error"])
        return "\n".join(lines)
    primary = result["matches"][0]
    lines.append(f"Hasil: {primary['kota']} (kode {primary['depan']})")
    system = "huruf pertama" if primary["system"] == "first" else "huruf terakhir"
    lines.append(f"Penentu: {system} seri belakang = {primary['letter']}")
    if primary["keterangan"]:
        lines.append(f"Keterangan: {primary['keterangan']}")
    others = result["matches"][1:]
    if others:
        lines.append("Alternatif lain di kode yang sama:")
        for m in others:
            ket = f" — {m['keterangan']}" if m["keterangan"] else ""
            lines.append(f"  - {m['kota']}{ket}")
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Lookup kota/kabupaten dari plat nomor (dinamis dari dataplat.csv).")
    ap.add_argument("plat", nargs="*", help='contoh: "W 1111 NDU" (tanpa plat: baca stdin)')
    ap.add_argument("--csv", default=str(Path(__file__).with_name("dataplat.csv")), help="path dataplat.csv")
    args = ap.parse_args(argv)

    try:
        text = Path(args.csv).read_text(encoding="utf-8")
    except OSError as e:
        print(f"Gagal membaca {args.csv}: {e}", file=sys.stderr)
        return 2
    rows = parse_csv_text(text)

    queries = [" ".join(args.plat)] if args.plat else [ln.strip() for ln in sys.stdin if ln.strip()]
    if not queries:
        ap.print_usage(sys.stderr)
        return 2
    status = 0
    for q in queries:
        result = lookup(rows, q)
        print(format_result(result))
        if result["error"]:
            status = 1
        print()
    return status


if __name__ == "__main__":
    raise SystemExit(main())
