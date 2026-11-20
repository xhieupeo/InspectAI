class ImageCollection:
    def __init__(self):
        self.images = []

    def add_image(self, image):
        self.images.append(image)

    def get_total_images(self):
        return len(self.images)

    def get_all_images(self):
        return self.images