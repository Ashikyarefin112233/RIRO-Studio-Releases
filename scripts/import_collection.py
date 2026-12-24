"""Validate and import an explicit, checksummed batch of public W3 assets."""
import hashlib,io,json,re,struct,zipfile
from pathlib import Path
inbox=Path("collection-inbox")
meta_path=inbox/"collection.json"
if not meta_path.is_file(): raise SystemExit("No pending face collection")
meta=json.loads(meta_path.read_text())
assert meta["schema"]=="riro-w3-collection-v1"
assert isinstance(meta["parts"],list) and 1<=len(meta["parts"])<=120
parts=[]
for i,entry in enumerate(meta["parts"]):
    name=f"part-{i:03d}.zipchunk"
    assert entry["name"]==name
    data=(inbox/name).read_bytes()
    assert len(data)==entry["size"] and len(data)<=800_000
    assert hashlib.sha256(data).hexdigest()==entry["sha256"]
    parts.append(data)
archive=b"".join(parts)
assert len(archive)<=80_000_000 and hashlib.sha256(archive).hexdigest()==meta["archive_sha256"]
out=Path("faces")
existing={hashlib.sha256(p.read_bytes()).hexdigest() for p in out.glob("*.bin")}
expected=meta["files"]
assert len(expected)==int(meta["face_count"])*2 and 1<=meta["face_count"]<=250
payloads={}
with zipfile.ZipFile(io.BytesIO(archive)) as z:
    infos=z.infolist()
    assert len(infos)==len(expected)==len({x.filename for x in infos})
    for info in infos:
        name=info.filename
        assert re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,99}\.(bin|png)",name)
        assert name in expected and not (out/name).exists()
        assert 0<info.file_size<=(894728 if name.endswith(".bin") else 2_000_000)
        data=z.read(info)
        assert len(data)==info.file_size and hashlib.sha256(data).hexdigest()==expected[name]
        if name.endswith(".bin"):
            assert len(data)>=4 and data[3]==2
            count=data[2]
            assert count>=2 and len(data)>=4+20*count
            records=[struct.unpack_from("<IHHHHHBBBBBB",data,4+i*20) for i in range(count)]
            types={r[7] for r in records}
            assert {137,138,142,143,144,152}.issubset(types)
            assert hashlib.sha256(data).hexdigest() not in existing
            existing.add(hashlib.sha256(data).hexdigest())
        else:assert data.startswith(b"\x89PNG\r\n\x1a\n")
        payloads[name]=data
bins=[name[:-4] for name in payloads if name.endswith(".bin")]
assert len(bins)==meta["face_count"]
assert all(stem+"-preview.png" in payloads for stem in bins)
for name,data in payloads.items():(out/name).write_bytes(data)
for entry in meta["parts"]:(inbox/entry["name"]).unlink()
meta_path.unlink()
print(f"Imported {len(bins)} validated W3 faces.")
