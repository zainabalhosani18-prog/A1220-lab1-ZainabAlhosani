# file_io.py
import os
import base64

def encode_file(path):
    """Read a file from disk and return its contents as a base64 string.

    Args:
        path: Path to the file to read.

    Returns:
        The base64-encoded file contents as a UTF-8 string.

    Raises:
        FileNotFoundError: If the file does not exist.
        OSError: If the file cannot be read.
    """
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

def list_files(dirpath):
    """Yield (filename, path) pairs for all files in a directory.

    This function lists the contents of `dirpath` (non-recursively) and yields
    only regular files.

    Args:
        dirpath: Path to the directory to scan.

    Yields:
        Tuples of (filename, filepath) for each regular file in the directory.

    Raises:
        FileNotFoundError: If the directory does not exist.
        NotADirectoryError: If `dirpath` is not a directory.
        OSError: If the directory cannot be listed.
    """
    for name in os.listdir(dirpath):
        path = os.path.join(dirpath, name)
        if os.path.isfile(path):
            yield name, path
