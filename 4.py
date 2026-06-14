class CustomFileWriter:
    def __init__(self, file_name, mode = 'w'):
        self.file_name = file_name
        self.mode = mode
        self.file = None

    def __enter__(self):
        self.file = open(self.file_name, self.mode)
        return self.file

    def __exit__(self, exc_type, exc, tb):
        if self.file:
            if not self.file.closed:
                self.file.close()
                
        
    