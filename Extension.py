def get_extension_type(path:str) -> str:
    
    split_path = path.split(".")
    
    ext = split_path[-1].lower()
    return "jpeg" if ext == "jpg" else ext