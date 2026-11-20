from image_model import ImageFile

def main(): 
    image = ImageFile(
        filename = "component_01",
        extension= "png",
        file_size = 2048
    )

    print(image.get_info())

if __name__ == "__main__":
    main()