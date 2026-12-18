"""Generate all pixel patterns in memory, independently of the detector."""
import hashlib
import json

import numpy as np
from PIL import Image, PngImagePlugin
import pytest

from photometaclean.cli.app import main
from photometaclean.metadata.feedback import feedback_text, snapshot
from photometaclean.metadata.findings import explain
from photometaclean.metadata.watermarks import declared_watermark, inspect_pixels
from test_findings import record


def write_pattern(path, payload):
    bits = np.unpackbits(np.frombuffer(payload, dtype=np.uint8))
    # Each synthetic block uses one of two chroma levels; dimensions span multiple bands.
    cells = np.resize(bits, (80, 90))
    raster = np.full((640, 720, 3), 120, dtype=np.uint8)
    raster[:, :, 2] += 23 * cells.repeat(8, axis=0).repeat(8, axis=1)
    Image.fromarray(raster).save(path, quality=100, subsampling=0)


@pytest.mark.parametrize("ext", [".png", ".jpg"])
@pytest.mark.parametrize("payload,method", [
    (b"StableDiffusionV1", "Stable Diffusion v1"),
    (bytes.fromhex("b3ec907bb19e"), "Stable Diffusion XL"),
])
def test_pixel_payload_in_images_without_metadata(tmp_path, ext, payload, method):
    path = tmp_path / ("test" + ext)
    write_pattern(path, payload)
    with Image.open(path) as image:
        assert inspect_pixels(image) == {"state": "detected", "matches": [method]}


def test_cli_separates_partial_from_exact_and_preserves_input(tmp_path, capsys):
    photo = tmp_path / "synthetic.png"
    write_pattern(photo, bytes.fromhex("b3ec907bb19f"))
    original = hashlib.sha256(photo.read_bytes()).digest()
    assert main(["analyze", str(photo), "--watermarks", "--workers", "2"]) == 0
    data = json.loads(capsys.readouterr().out)["analysis"]
    assert data["pixel_watermarks"] == {"state": "partial", "matches": [], "candidates": ["Stable Diffusion XL"]}
    assert "Ähnliches Pixelmuster" in explain(data, "de").text
    data["pixel_watermarks"]["candidates"].append("private text")
    report = feedback_text({"data": data, "task": "analyze"}, "de")
    assert "Ähnliches Pixelmuster" in report and "private text" not in report
    assert not data["classification"]["declarations"]
    assert main(["analyze", str(photo), "--workers", "1"]) == 0
    assert "pixel_watermarks" not in json.loads(capsys.readouterr().out)["analysis"]
    assert hashlib.sha256(photo.read_bytes()).digest() == original


def test_metadata_text_cannot_manufacture_pixel_match(tmp_path):
    tags = PngImagePlugin.PngInfo()
    tags.add_text("Description", "StableDiffusionV1 · TrustMark · SynthID")
    photo = tmp_path / "photo.png"
    Image.new("RGB", (480, 320), "red").save(photo, pnginfo=tags)
    with Image.open(photo) as image:
        assert inspect_pixels(image)["state"] == "no_match"


def test_format_and_dimension_limits_are_explicit(tmp_path):
    for name, mode, size, state in [("small.png", "RGB", (240, 512), "dimensions"),
                                    ("alpha.png", "RGBA", (256, 256), "unsupported"),
                                    ("photo.tif", "RGB", (256, 256), "unsupported")]:
        path = tmp_path / name
        Image.new(mode, size).save(path)
        with Image.open(path) as image:
            assert inspect_pixels(image) == {"state": state, "matches": []}


def test_only_registered_watermark_declarations_are_explained():
    data = record(state="Invalid", failures=("claimSignature.mismatch",))
    assertion = {"label": "c2pa.soft-binding__1", "data": {"alg": "com.adobe.trustmark.Q",
                 "blocks": [{"scope": {}, "value": "private identifier"}]}}
    data["manifest"]["manifests"]["current"]["assertions"].append(assertion)
    finding = explain(data, "de")
    assert "Manifest nennt ein Wasserzeichen-Verfahren · com.adobe.trustmark.Q" in finding.text
    assert "Prüfung fehlgeschlagen" in finding.headline
    assert "Pixelprüfung" not in finding.text
    assert "private identifier" not in str(snapshot(data))
    assert not declared_watermark({**assertion, "data": {"alg": "com.adobe.icn.dense"}})
    assert not declared_watermark({**assertion, "label": "vendor.soft-binding"})
    assert not declared_watermark({**assertion, "data": {"alg": []}})


def test_jpeg_pixel_check_applies_to_primary_image_only(tmp_path):
    primary = tmp_path / "main.jpg"
    auxiliary = tmp_path / "extra.jpg"
    Image.new("RGB", (512, 512), "brown").save(primary)
    write_pattern(auxiliary, b"StableDiffusionV1")
    from photometaclean.metadata.analysis import analyze
    primary.write_bytes(primary.read_bytes() + auxiliary.read_bytes())
    data = analyze(primary, watermarks=True)
    assert len(data["codestreams"]) == 2
    assert data["pixel_watermarks"] == {"state": "no_match", "matches": []}
