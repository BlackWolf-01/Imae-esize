import cv2
image = cv2.imread('imagin.jpeg')
cv2.namedWindow('LoadedImage',cv2.WINDOW_NORMAL)
x = cv2.resizeWindow('LoadedImage',200,200)
y = cv2.resizeWindow('LoadedImage',400,400)
z = cv2.resizeWindow('LoadedImage',600,600)
cv2.imshow('LoadedImage',image)
print('Choose option: (1), (2) or (3)')
while True:
    choice=input('Enter you choice')
    if choice == '1':
        cv2.imshow(x)
    elif choice == '2':
        cv2.imshow(y)
    elif choice == '3':
        cv2.imshow(z)
    cv2.destroyAllWindows()
    print(f'ImageDimensions:{image.shape}')