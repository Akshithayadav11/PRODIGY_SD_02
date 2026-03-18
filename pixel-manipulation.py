from PIL import Image

def encrypt_image(image_path, key):
    img = Image.open(image_path)
    pixels = img.load()

    for i in range(img.size[0]):
        for j in range(img.size[1]):
            r, g, b = pixels[i, j]

            r = (r + key) % 256
            g = (g + key) % 256
            b = (b + key) % 256

            pixels[i, j] = (r, g, b)

    img.save("encrypted_image.png")
    print("Image Encrypted Successfully!")

def decrypt_image(image_path, key):
    img = Image.open(image_path)
    pixels = img.load()

    for i in range(img.size[0]):
        for j in range(img.size[1]):
            r, g, b = pixels[i, j]

            r = (r - key) % 256
            g = (g - key) % 256
            b = (b - key) % 256

            pixels[i, j] = (r, g, b)

    img.save("decrypted_image.png")
    print("Image Decrypted Successfully!")

# User Input
choice = input("Enter E for Encrypt or D for Decrypt: ")
path = input("Enter Image Path: ")
key = int(input("Enter Secret Key: "))

if choice == 'E':
    encrypt_image(path, key)

elif choice == 'D':
    decrypt_image(path, key)