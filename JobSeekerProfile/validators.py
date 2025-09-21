from django.core.exceptions import ValidationError
from django.template.defaultfilters import filesizeformat
import os

# Max file size: 5 MB
MAX_FILE_SIZE = 5 * 1024 * 1024    # 5 MB
ALLOWED_RESUME_EXTENSIONS = ['.pdf', '.doc', '.docx']
ALLOWED_IMAGE_EXTENSIONS = ['.jpg', '.jpeg', '.png']

def validate_resume_file(value):
    ext = os.path.splitext(value.name)[1].lower()
    if ext not in ALLOWED_RESUME_EXTENSIONS:
        raise ValidationError(f"Unsupported file extension '{ext}'. Allowed: {', '.join(ALLOWED_RESUME_EXTENSIONS)}")

    if value.size > MAX_FILE_SIZE:
        raise ValidationError(f"Resume file too large. Max size is {filesizeformat(MAX_FILE_SIZE)}.")

def validate_image_file(value):
    ext = os.path.splitext(value.name)[1].lower()
    if ext not in ALLOWED_IMAGE_EXTENSIONS:
        raise ValidationError(f"Unsupported image extension '{ext}'. Allowed: {', '.join(ALLOWED_IMAGE_EXTENSIONS)}")

    if value.size > MAX_FILE_SIZE:
        raise ValidationError(f"Image file too large. Max size is {filesizeformat(MAX_FILE_SIZE)}.")
