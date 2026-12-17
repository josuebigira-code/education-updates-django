"""Cloudinary storage for uploaded images and PDF files."""
import uuid
from pathlib import PurePosixPath

import cloudinary
import cloudinary.uploader
import cloudinary.utils
from django.core.files.storage import Storage
from django.utils.deconstruct import deconstructible

IMAGE_EXTENSIONS = {
    '.jpg', '.jpeg', '.png', '.gif', '.webp', '.bmp', '.svg', '.avif', '.heic',
}


@deconstructible
class CloudinaryStorage(Storage):
    """Store files on Cloudinary. The CLOUDINARY_URL variable sets the account."""

    def _resource_type(self, name):
        ext = PurePosixPath(name).suffix.lower()
        return 'image' if ext in IMAGE_EXTENSIONS else 'raw'

    def _save(self, name, content):
        path = PurePosixPath(name)
        unique = f'{path.stem}-{uuid.uuid4().hex[:8]}{path.suffix}'
        public_id = str(path.with_name(unique))
        result = cloudinary.uploader.upload(
            content,
            public_id=public_id,
            resource_type=self._resource_type(name),
            overwrite=True,
            unique_filename=False,
            use_filename=False,
        )
        return result['public_id']

    def url(self, name):
        if not name:
            return ''
        url, _ = cloudinary.utils.cloudinary_url(
            name, resource_type=self._resource_type(name), secure=True
        )
        return url

    def delete(self, name):
        if not name:
            return
        cloudinary.uploader.destroy(
            name, resource_type=self._resource_type(name), invalidate=True
        )

    def exists(self, name):
        return False

    def get_available_name(self, name, max_length=None):
        # _save adds a unique suffix, so the name is always free.
        return name

    def size(self, name):
        return 0
