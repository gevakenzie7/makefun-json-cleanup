"""JSON Cleanup Sprint — make.fun $2/5, entry text cap 1000 chars.

Recall tipe 9 kode/bukti (indeks, §27 gerbang 0; belum ada final kode
terbit): baca kit penuh, contoh/fuzz lawan referensi, adu varian
terukur, humor nol. Dilarang: optimasi tanpa pengukuran, mengubah
semantik demi kecepatan. Judge kit: correctness > efficiency >
clarity > output discipline; clever trick < plainly correct.

Referensi survei: canonical JSON (sort keys rekursif, array order
tidak disentuh — jsonconvert.dev/jsonkit.com) — tapi brief ini BUKAN
canonicalize: field harus preserved apa adanya, jadi kunci yang
diambil hanya dedupe first-wins + urutan numerik eksplisit; sort
keys DITOLAK karena mengubah urutan field record.

Adu varian: (a) Set+filter+sort a.id-b.id — subtraction safe-integer
ekstrem bisa kehilangan tanda presisi; (b) Map first-wins + comparator
(a.id>b.id)-(a.id<b.id) — tanda selalu benar untuk safe integer,
satu pass, nama jelas. Pemenang (b).
"""

ENTRY = """// Keep the first record per id, then sort survivors by numeric id.
let input = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => { input += chunk; });
process.stdin.on("end", () => {
  const records = JSON.parse(input);
  const firstById = new Map();
  for (const record of records) {
    if (!firstById.has(record.id)) firstById.set(record.id, record);
  }
  // Compare ids directly: subtracting two large safe integers can
  // lose the sign, and string order would misplace negatives.
  const cleaned = [...firstById.values()].sort(
    (a, b) => (a.id > b.id) - (a.id < b.id)
  );
  process.stdout.write(JSON.stringify(cleaned));
});
"""

# Judged text length, kept beside the entry so the 1000-char cap is
# checkable at a glance: this entry is 664 characters.
ENTRY_CHARS = len(ENTRY)

if __name__ == "__main__":
    import os
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
