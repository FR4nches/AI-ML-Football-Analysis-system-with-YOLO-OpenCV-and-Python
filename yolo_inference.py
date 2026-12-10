from ultralytics import YOLO

model = YOLO('yolov8x')

results = model.predict('a94074b8-8b78-4527-bc66-d6cd6385c0df.mov', save=True)
print(results[0])
print('========================================')
for box in results[0].boxes:
    print(box)