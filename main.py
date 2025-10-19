import cv2

def main():
    image_path = 'example.jpg'
    image = cv2.imread(image_path)

    if image is None:
        print(f"Couldnt load image {image_path}")
        return

    sizes = {
        'Small': (200, 200),
        'Medium': (400, 400),
        'Large': (600, 600)
    }

    for name, any in sizes.items():
        resized = cv2.resize(image, any)
        cv2.imshow(f"{name} Image", resized)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
