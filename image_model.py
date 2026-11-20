class ImageFile:
    def __init__(self, filename, extension, file_size):
        self.filename = filename
        self.extension = extension
        self.file_size = file_size

    def get_info(self):
        return {
            "filename": self.filename,
            "extension": self.extension,
            "file_size": self.file_size
        }