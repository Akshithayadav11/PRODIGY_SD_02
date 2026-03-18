from PIL import Image

# Function to encrypt image
def encrypt_image(image_path, key):
    img = Image.open(image_path)
    pixels = img.load()

    width, height = img.size

    for i in range(width):
        for j in range(height):
            r, g, b = pixels[i, j]

            r = (r + key) % 256
            g = (g + key) % 256
            b = (b + key) % 256

            pixels[i, j] = (r, g, b)

    img.save("encrypted_image.png")
    print("Image Encrypted Successfully!")


# Function to decrypt image
def decrypt_image(image_path, key):
    img = Image.open(image_path)
    pixels = img.load()

    width, height = img.size

    for i in range(width):
        for j in range(height):
            r, g, b = pixels[i, j]

            r = (r - key) % 256
            g = (g - key) % 256
            b = (b - key) % 256

            pixels[i, j] = (r, g, b)

    img.save("decrypted_image.png")
    print("Image Decrypted Successfully!")


# Main program
choice = input("Enter E for Encrypt or D for Decrypt: ")
image_path = input("Enter Image Path: ")
key = int(input("Enter Secret Key (number): "))

if choice.upper() == "E":
    encrypt_image(image_path, key)

elif choice.upper() == "D":
    decrypt_image(image_path, key)

else:
    print("Invalid Choice!")