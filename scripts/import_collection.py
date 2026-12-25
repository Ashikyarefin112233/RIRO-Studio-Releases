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
# Optional atomic replacement of the earlier Aura collection, with exact Git blob identities.
# Validate every removal before touching any existing catalog asset.
replace=meta.get("replace_aura_v1",{})
if replace:
    assert isinstance(replace,dict) and len(replace)==200
    actual={p.name for p in out.glob("Digital-Premium-Aura-*") if p.is_file()}
    assert actual==set(replace)
    assert sum(n.endswith(".bin") for n in replace)==100
    assert all(n.endswith(".bin") or n.endswith("-preview.png") for n in replace)
    for name,sha in replace.items():
        assert re.fullmatch(r"Digital-Premium-Aura-[A-Za-z0-9-]+\.(bin|png)",name)
        data=(out/name).read_bytes()
        assert hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()==sha
expected=meta["files"]
# Exact-name alignment repair: require every replaced object to match the
# published catalog blob; validate the complete payload before any write.
repair=meta.get("repair_signature_v1",{})
if repair:
    assert not replace and isinstance(repair,dict) and len(repair)==200
    assert set(repair)==set(expected)
    current={p.name for p in out.glob("Digital-Premium-Signature-*") if p.is_file()}
    assert current==set(repair)
    for name,sha in repair.items():
        assert re.fullmatch(r"Digital-Premium-Signature-[A-Za-z0-9-]+\.(bin|png)",name)
        old_data=(out/name).read_bytes()
        assert hashlib.sha1(b"blob "+str(len(old_data)).encode()+b"\0"+old_data).hexdigest()==sha
assert len(expected)==int(meta["face_count"])*2 and 1<=meta["face_count"]<=250
payloads={}
with zipfile.ZipFile(io.BytesIO(archive)) as z:
    infos=z.infolist()
    assert len(infos)==len(expected)==len({x.filename for x in infos})
    for info in infos:
        name=info.filename
        assert re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,99}\.(bin|png)",name)
        assert name in expected and (not (out/name).exists() or name in repair)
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
if repair: assert len(bins)==100
assert all(stem+"-preview.png" in payloads for stem in bins)
if replace:
    assert len(bins)==100 and all(stem.startswith("Digital-Premium-Signature-") for stem in bins)
    assert all(stem+"-preview.png" in replace for stem in [n[:-4] for n in replace if n.endswith(".bin")])
    for name in replace:(out/name).unlink()
for name,data in payloads.items():(out/name).write_bytes(data)
for entry in meta["parts"]:(inbox/entry["name"]).unlink()
meta_path.unlink()
print(f"Imported {len(bins)} validated W3 faces.")


