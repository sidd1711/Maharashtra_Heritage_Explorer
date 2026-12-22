import os
from django.core.exceptions import ValidationError
from PIL import Image, UnidentifiedImageError

ALLOWED_IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.webp'}
MAX_IMAGE_SIZE_BYTES = 5 * 1024 * 1024  # 5 MB


def validate_image_file(file_obj):
    """Validate uploaded image extension, size limit, and real image binary integrity."""
    if not file_obj:
        return

    ext = os.path.splitext(file_obj.name)[1].lower()
    if ext not in ALLOWED_IMAGE_EXTENSIONS:
        raise ValidationError(
            'Unsupported image format. Allowed formats: JPG, JPEG, PNG, WEBP.'
        )

    if file_obj.size > MAX_IMAGE_SIZE_BYTES:
        raise ValidationError('Image file size must not exceed 5 MB.')

    try:
        pos = file_obj.tell()
    except Exception:
        pos = None

    try:
        img = Image.open(file_obj)
        img.verify()
    except (UnidentifiedImageError, Exception) as exc:
        raise ValidationError('Uploaded file is not a valid or safe image.') from exc
    finally:
        if pos is not None:
            try:
                file_obj.seek(pos)
            except Exception:
                pass
