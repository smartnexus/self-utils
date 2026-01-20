def list_directory(path, only_files=True, filter=None):
    """List files or directories in a given path, with optional filtering.
    Parameters
    ----------
    path : str
        The directory path to list contents from.
    only_files : bool, optional
        If True, list only files. If False, list only directories. Default is True.
    filter : str, optional
        A substring to filter the listed items. Only items containing this substring will be included.
    Returns
    -------
    list
        A sorted list of files or directories in the specified path, filtered as requested.
    """
    from os import listdir
    from os.path import isfile, join

    if only_files:
        list = [f for f in listdir(path) if isfile(join(path, f))]
    else:
        list = [f for f in listdir(path) if not isfile(join(path, f))] 
    list = [f for f in list if not f.startswith('.')]

    if filter is not None:
        list = [f for f in list if filter in f]
    list.sort()
    return list

def compute_file_hash(file_path, algorithm='sha256'):
    """Compute the hash of a file using the specified algorithm."""
    import hashlib
    
    hash_func = hashlib.new(algorithm)
    
    with open(file_path, 'rb') as file:
        # Read the file in chunks of 8192 bytes
        while chunk := file.read(8192):
            hash_func.update(chunk)
    
    return hash_func.hexdigest()