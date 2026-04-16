from PIL import Image
from tkinter import filedialog
from Extension import get_extension_type

import io
import base64
import tkinter as tk

def get_image_from_user() -> list[str] | None:
    
    """
    Gets user image by pulling up new window for user to select image file from.
    
    Returs out a list of [the image as bytes, and the image file extension]
    """
    
    root = tk.Tk()
    root.withdraw()
    
    path = filedialog.askopenfilename(
        title="Select an image",
        filetypes=[("Image files", "*.png *.jpg *.jpeg *.gif *.bmp *.webp")]
    )
    
    if not path:
        
        return
    
    extension_type = get_extension_type(path)
    
    # opens the image in the argument path
    image = Image.open(path)

    # opens empty stream
    byte_stream = io.BytesIO()
    # uses pillow to convert the image bytes into PNG bytes and pass them into the byte_stream
    image.save(byte_stream, format=extension_type)

    # encodes the bytestream and decodes into utf-8
    image_data = base64.b64encode(byte_stream.getvalue()).decode("utf-8")
    
    return [image_data, extension_type]