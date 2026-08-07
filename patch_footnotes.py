import zipfile, os, sys

src = "AEP_Pipeline_Volume_Coverage_June2026.docx"
tmp = src + ".tmp"

with zipfile.ZipFile(src) as zin:
    names = zin.namelist()
    data = {n: zin.read(n) for n in names}

FP = '<w:footnotePr><w:numRestart w:val="continuous"/></w:footnotePr>'

# 1) Document-level default in settings.xml
s = data["word/settings.xml"].decode("utf-8")
if "w:footnotePr" not in s:
    s = s.replace('<w:evenAndOddHeaders w:val="false"/>',
                  '<w:evenAndOddHeaders w:val="false"/>' + FP)
    data["word/settings.xml"] = s.encode("utf-8")
    print("patched settings.xml")

# 2) Section-level override in document.xml sectPr (before <w:pgSz>)
doc = data["word/document.xml"].decode("utf-8")
if "<w:footnotePr>" not in doc:
    doc = doc.replace("<w:pgSz", FP + "<w:pgSz", 1)
    data["word/document.xml"] = doc.encode("utf-8")
    print("patched document.xml sectPr")

# 3) Footer PAGE field: give it a sized result run so the page number matches the footer text
RPR = '<w:rPr><w:rFonts w:ascii="Garamond" w:cs="Garamond" w:eastAsia="Garamond" w:hAnsi="Garamond"/><w:color w:val="2E3D5F"/><w:sz w:val="18"/><w:szCs w:val="18"/></w:rPr>'
old_fld = '<w:fldChar w:fldCharType="separate"/><w:fldChar w:fldCharType="end"/>'
new_fld = '<w:fldChar w:fldCharType="separate"/></w:r><w:r>' + RPR + '<w:t>1</w:t></w:r><w:r>' + RPR + '<w:fldChar w:fldCharType="end"/>'
for n in list(data.keys()):
    if n.startswith("word/footer") and n.endswith(".xml"):
        f = data[n].decode("utf-8")
        if old_fld in f:
            data[n] = f.replace(old_fld, new_fld).encode("utf-8")
            print("patched", n, "page-number size")

with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
    for n in names:
        zout.writestr(n, data[n])
os.replace(tmp, src)
