"""Read-only, offline checks for published Stable Diffusion pixel payloads."""
import re

PIXEL_PATTERNS = {"Stable Diffusion v1": b"StableDiffusionV1",
                  "Stable Diffusion XL": bytes.fromhex("b3ec907bb19e")}
# Exact identifiers from the C2PA soft binding registry. Fingerprints are distinct.
DECLARED_WATERMARKS = {
    "com.adobe.trustmark.Q", "com.adobe.trustmark.C", "com.adobe.trustmark.P",
    "com.adobe.trustmark.F", "com.digimarc.validate.1", "com.microsoft.invismark.1",
    "ai.steg.api", "ai.trufo.pawprint.watermark",
}


def declared_watermark(assertion):
    """Return a known method explicitly named in a C2PA soft binding assertion."""
    if not isinstance(assertion, dict):
        return None
    label, data = assertion.get("label"), assertion.get("data")
    if (isinstance(label, str) and re.fullmatch(r"c2pa\.soft-binding(?:__\d+)?", label)
            and isinstance(data, dict)):
        algorithm = data.get("alg")
        if isinstance(algorithm, str) and algorithm in DECLARED_WATERMARKS:
            return algorithm
    return None


def inspect_pixels(image):
    """Match complete public payloads in the primary stored RGB raster, in bounded bands."""
    import numpy as np

    width = image.width // 8 * 8
    height = image.height // 8 * 8
    if (image.format not in {"JPEG", "MPO", "PNG"} or image.mode != "RGB"
            or image.format == "PNG" and getattr(image, "is_animated", False)):
        return {"state": "unsupported", "matches": []}
    if width < 256 or height < 256 or image.width > 65536:
        return {"state": "dimensions", "matches": []}

    patterns = {name: np.unpackbits(np.frombuffer(payload, dtype=np.uint8))
                for name, payload in PIXEL_PATTERNS.items()}
    votes = {name: np.zeros(len(bits), dtype=np.int64) for name, bits in patterns.items()}
    # Each 8 x 8 block casts one vote. Keep all blocks in their stored raster order.
    band_height = 8 * max(1, 262144 // (width * 8))
    offset = 0
    for top in range(0, height, band_height):
        bottom = min(height, top + band_height)
        with image.crop((0, top, width, bottom)) as band:
            rgb = np.asarray(band).astype(np.int32)
        r, g, b = rgb.transpose(2, 0, 1)
        # 8-bit OpenCV YUV transform used by the original writers.
        y = (4899 * r + 9617 * g + 1868 * b + 8192) >> 14
        u = np.clip(128 + (((b - y) * 8061 + 8192) >> 14), 0, 255)
        # Twice the Haar low-pass coefficient for each 2 x 2 patch.
        sums = u[::2, ::2] + u[1::2, ::2] + u[::2, 1::2] + u[1::2, 1::2]
        blocks = sums.reshape((bottom - top) // 8, 4, width // 8, 4).transpose(0, 2, 1, 3)
        peak = blocks.reshape(-1, 16)[:, 1:].max(axis=1)
        ones = (peak % 72) > 36
        indices = np.arange(offset, offset + ones.size)
        for name, counts in votes.items():
            counts += np.bincount(indices[ones] % counts.size, minlength=counts.size)
        offset += ones.size

    matches, partial = [], []
    for name, bits in patterns.items():
        total = offset // bits.size + (np.arange(bits.size) < offset % bits.size)
        margin = 2 * votes[name] - total
        different = np.count_nonzero(np.where(bits, margin <= 0, margin >= 0))
        if different == 0:
            matches.append(name)
        elif different <= 2:
            partial.append(name)
    if partial and not matches:
        return {"state": "partial", "matches": [], "candidates": partial}
    return {"state": "detected" if matches else "no_match", "matches": matches}


def pixel_summary(check, t):
    if check["state"] == "detected":
        return t("Pixel watermark detected", "Wasserzeichen in den Bildpunkten gefunden") + " · " + ", ".join(check["matches"])
    if check["state"] == "partial":
        return t("Similar pixel pattern, inconclusive", "Ähnliches Pixelmuster, Ergebnis offen") + " · " + ", ".join(check["candidates"])
    if check["state"] == "no_match":
        return t("No exact SD v1 or SDXL watermark match", "Kein exakter Treffer für SD v1 oder SDXL")
    if check["state"] == "dimensions":
        return t("Pixel check unavailable for these dimensions", "Pixelprüfung für diese Bildgröße nicht verfügbar")
    return t("Pixel check unavailable for this image format", "Pixelprüfung für dieses Bildformat nicht verfügbar")
