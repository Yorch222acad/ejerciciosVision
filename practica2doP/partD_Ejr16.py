from ultralytics import YOLO

# Load a pretrained YOLOv8 model
model = YOLO('yolov8n.pt')  # nano model (yolov8s.pt, yolov8m.pt, yolov8l.pt, yolov8x.pt also available)

# Run detection on an image
results = model('Vision\ImgOriginales\Lenna.png')

# Display results
results[0].show()

# Optionally, save results
#results[0].save('output.png')

# Access detection data
for result in results:
    boxes = result.boxes  # Boxes object with detection data
    print(f"Number of detections: {len(boxes)}")
    
    # Print class names and confidences
    for box in boxes:
        class_id = int(box.cls[0])
        confidence = float(box.conf[0])
        class_name = result.names[class_id]
        print(f"Detected: {class_name} with confidence {confidence:.2f}")