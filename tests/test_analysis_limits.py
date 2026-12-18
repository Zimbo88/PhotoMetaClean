from pathlib import Path
import shutil

from PIL import Image
import pytest

from photometaclean.core.batch import analyze_one
from photometaclean.formats.jpeg import scan_end
from photometaclean.metadata import analysis
from photometaclean.metadata.classification import interpret


def test_oversize_before_extraction(tmp_path, monkeypatch):
    path = tmp_path / "large.bin"
    path.write_bytes(b"1234")
    monkeypatch.setattr(analysis, "MAX_INPUT", 3)
    result = analyze_one(path)
    assert result["classification"] == interpret({})
    assert "regular file" in result["error"]


def test_extra_jpeg_pixel_budget(tmp_path, monkeypatch):
    path = tmp_path / "two.jpg"
    first = tmp_path / "first.jpg"
    Image.new("RGB", (4, 4)).save(first)
    path.write_bytes(first.read_bytes() * 2)
    monkeypatch.setattr(analysis, "MAX_STREAM_PIXELS", 20)
    monkeypatch.setattr(analysis, "exif_metadata", lambda p: ({}, ""))
    with pytest.raises(ValueError, match="codestream pixel"):
        analysis.analyze(path)


@pytest.mark.parametrize("progressive", [False, True])
def test_standalone_jpeg_hashes_each_frame_once(tmp_path, monkeypatch, progressive):
    path = tmp_path / "frame.jpg"
    Image.new("RGB", (37, 19), "teal").save(path, progressive=progressive)
    with Image.open(path) as im:
        expected = analysis.digest(im.tobytes())
    calls = []
    real_digest = analysis.pixel_digest

    def count(frame):
        calls.append(frame.size)
        return real_digest(frame)

    monkeypatch.setattr(analysis, "pixel_digest", count)
    monkeypatch.setattr(analysis, "exif_metadata", lambda p: ({}, ""))
    result = analysis.analyze(path)
    assert calls == [(37, 19)]
    assert result["frames"][0]["pixels"] == expected
    assert result["codestreams"] == [dict(offset=0, size=path.stat().st_size,
                                         resolution=[37, 19], mode="RGB", pixels=expected)]
    monkeypatch.setattr(analysis, "MAX_STREAM_PIXELS", 36 * 19)
    with pytest.raises(ValueError, match="codestream pixel"):
        analysis.analyze(path)


def test_distinct_auxiliary_stream_still_decoded(tmp_path, monkeypatch):
    main, gain = tmp_path / "main.jpg", tmp_path / "gain.jpg"
    Image.new("RGB", (16, 8), "blue").save(main)
    Image.new("L", (4, 2), 128).save(gain)
    with Image.open(gain) as im:
        gain_hash = analysis.digest(im.tobytes())
    offset = main.stat().st_size
    main.write_bytes(main.read_bytes() + gain.read_bytes())
    monkeypatch.setattr(analysis, "exif_metadata", lambda p: ({}, ""))
    first, second = analysis.analyze(main)["codestreams"]
    assert first["pixels"] != gain_hash
    assert second == dict(offset=offset, size=gain.stat().st_size, resolution=[4, 2],
                          mode="L", pixels=gain_hash)


def test_scan_end_preserves_stuffing_restarts_and_marker_fill():
    entropy = b"\x05\xff\x00\x72\xff\xd0\x24\xff\xff\xd7\x33"
    assert scan_end(entropy + b"\xff\xff\xd9", 0) == len(entropy)
    assert scan_end(b"\xff\xff\xff\xd9", 1) == 1
    with pytest.raises(ValueError, match="Unterminated JPEG scan"):
        scan_end(entropy + b"\xff", 0)


def test_analysis_classification(tmp_path, monkeypatch):
    path = tmp_path / "ordinary.png"
    im = Image.new("RGB", (17, 21), "green")
    im.save(path)
    tags = {"XMP-iptcExt:DigitalSourceType":
            "http://cv.iptc.org/newscodes/digitalsourcetype/digitalCapture"}
    monkeypatch.setattr(analysis, "exif_metadata", lambda p: (tags, ""))
    result = analysis.analyze(path)
    assert result["classification"] == interpret(tags)
    assert result["frames"][0]["pixels"] == analysis.digest(im.tobytes())


@pytest.mark.skipif(not shutil.which("exiftool"), reason="requires ExifTool")
def test_exiftool_unknown(tmp_path):
    path = tmp_path / "unknown.bin"
    path.write_bytes(bytes(range(128)))
    assert "error" in analyze_one(path)
