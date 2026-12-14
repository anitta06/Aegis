import cv2
import numpy as np


def decode_qr(image_bytes: bytes) -> str | None:
    """
    Decode a QR code from image bytes.

    Returns:
        Decoded QR text if found, otherwise None.
    """

    try:
        # Convert image bytes into a NumPy array
        image_array = np.frombuffer(image_bytes, dtype=np.uint8)

        # Convert the array into an image
        image = cv2.imdecode(image_array, cv2.IMREAD_COLOR)

        # Check whether the image was loaded successfully
        if image is None:
            return None

        # Create a QR code detector
        detector = cv2.QRCodeDetector()

        # Decode the QR code
        decoded_text, points, _ = detector.detectAndDecode(image)

        # Return the decoded text if available
        if decoded_text:
            return decoded_text

        return None

    except Exception:
        return None