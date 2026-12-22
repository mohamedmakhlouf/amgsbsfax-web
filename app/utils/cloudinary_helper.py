# app/utils/cloudinary_helper.py 21-12-2026
import os
import uuid
from werkzeug.utils import secure_filename

def upload_file(file_obj, folder='amgsbsfax', resource_type='auto'):
    """Upload un fichier vers Cloudinary."""
    try:
        import cloudinary.uploader
        options = {'folder': folder, 'resource_type': resource_type}

        # PowerPoint et Word : garder le nom et l'extension
        nom, ext = os.path.splitext(file_obj.filename or '')
        ext = ext.lower()
        if ext in ('.ppt', '.pptx', '.doc', '.docx'):
            nom = secure_filename(nom)[:60] or 'document'
            options['resource_type'] = 'raw'
            options['public_id'] = f"{nom}_{uuid.uuid4().hex[:6]}{ext}"

        return cloudinary.uploader.upload(file_obj, **options)
    except Exception as e:
        print(f"Cloudinary upload error: {e}")
        return {'secure_url': '', 'public_id': ''}

def delete_file(public_id, resource_type='image'):
    """Supprime un fichier de Cloudinary."""
    try:
        import cloudinary.uploader
        cloudinary.uploader.destroy(public_id, resource_type=resource_type)
    except Exception as e:
        print(f"Cloudinary delete error: {e}")