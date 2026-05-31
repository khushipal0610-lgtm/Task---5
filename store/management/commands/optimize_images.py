from django.core.management.base import BaseCommand
from PIL import Image
import os
from django.conf import settings

class Command(BaseCommand):
    help = 'Optimize all product images'
    
    def handle(self, *args, **options):
        media_root = settings.MEDIA_ROOT
        optimized_count = 0
        
        for root, dirs, files in os.walk(media_root):
            for file in files:
                if file.lower().endswith(('.png', '.jpg', '.jpeg', '.gif')):
                    filepath = os.path.join(root, file)
                    try:
                        img = Image.open(filepath)
                        if img.mode in ('RGBA', 'P'):
                            img = img.convert('RGB')
                        
                        # Resize if too large
                        if max(img.size) > 1200:
                            img.thumbnail((1200, 1200), Image.Resampling.LANCZOS)
                        
                        # Save with optimization
                        img.save(filepath, optimize=True, quality=85)
                        optimized_count += 1
                        self.stdout.write(f'Optimized: {filepath}')
                    except Exception as e:
                        self.stderr.write(f'Error optimizing {filepath}: {e}')
        
        self.stdout.write(self.style.SUCCESS(f'Successfully optimized {optimized_count} images'))