import cv2
import os

classes = ['ball', 'goalkeeper', 'player', 'referee']

def annotate_images(input_dir, mode='train'):
    """
    Annotate images by adding a category label to each image filename.
    
    Args:
        input_dir (str): Path to the directory containing input images.
        output_dir (str): Path to the directory where annotated images will be saved.
        mode (str): Mode of operation, e.g., 'train', 'test', or 'valid'. Defaults to 'train'.
    """
    
    for img_file in os.listdir(os.path.join(input_dir, mode, "images")):
        if img_file.endswith('.jpg'):
            img = cv2.imread(os.path.join(input_dir, mode, "images", img_file))
            
            anno_file = img_file.split('.')[0] + '.txt'
            with open(os.path.join(input_dir, mode, "labels", anno_file), 'r') as f:
                while True:
                    line = f.readline()[:-1]
                    if not line:
                        break
                    parts = line.split(' ')
                    class_name = classes[int(parts[0])]
                    x = int(float(parts[1]) * 1920)
                    y = int(float(parts[2]) * 1080)
                    w = int(float(parts[3]) * 1920)                    
                    h = int(float(parts[4]) * 1080)
                    
                    # Annotate the image
                    cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 1)
                    
                    (text_w, text_h), _ = cv2.getTextSize(class_name, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 1)
                    cv2.rectangle(img, (x, y - text_h - 6), (x + text_w + 6, y), (255, 0, 0), cv2.FILLED)
                    cv2.putText(img, class_name, (x + 3, y - 4), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
            
            # Show the annotated image
            cv2.imshow('Annotated Image', img)
            cv2.waitKey(1)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    input_dir = 'datasets/SoccerDetection'  # Replace with your input directory path
    mode = 'train'  # Change to 'test' or 'valid' as needed
    annotate_images(input_dir, mode)