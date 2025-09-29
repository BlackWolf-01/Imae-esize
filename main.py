import cv2
image = cv2.imread('imagin.jpeg')
if image is None:
    print("Error: Could not load image 'imagin.jpeg'")
    exit()
cv2.namedWindow('LoadedImage', cv2.WINDOW_NORMAL)
print('Choose option: (1), (2) or (3)')
while True:
    choice = input('Enter your choice: ')
    if choice == '1':
        cv2.resizeWindow('LoadedImage', 200, 200)
    elif choice == '2':
        cv2.resizeWindow('LoadedImage', 400, 400)
    elif choice == '3':
        cv2.resizeWindow('LoadedImage', 600, 600)
    else:
        print("Invalid choice. Please enter 1, 2, or 3.")
        continue
    cv2.imshow('LoadedImage', image)
    key = cv2.waitKey(0) & 0xFF
    if key == ord('q') or key == 27:
        break
print(f'Image Dimensions: {image.shape}')
cv2.destroyAllWindows()