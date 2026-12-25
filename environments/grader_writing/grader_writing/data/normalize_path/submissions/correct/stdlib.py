import posixpath
def normalize(path):
    return posixpath.normpath("/" + path.lstrip("/"))
