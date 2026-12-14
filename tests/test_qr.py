import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import cv2
import numpy as np
import qrcode

from qr import decode_qr


def test_qr_decode():
    # Generate a QR code
    qr = qrcode.make("https://example.com")

    # Convert QR image into bytes
    import io
    buffer = io.BytesIO()
    qr.save(buffer, format="PNG")
    image_bytes = buffer.getvalue()

    # Decode the QR code
    result = decode_qr(image_bytes)

    assert result == "https://example.com"


def test_blank_image():
    # Create a blank image
    blank_image = np.zeros((300, 300, 3), dtype=np.uint8)

    # Convert it into bytes
    success, encoded_image = cv2.imencode(".png", blank_image)

    assert success

    result = decode_qr(encoded_image.tobytes())

    assert result is None


if __name__ == "__main__":
    test_qr_decode()
    test_blank_image()
    print("All QR tests passed!")