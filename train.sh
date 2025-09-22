yolo task=detect mode=train data=datasets/SoccerDetection/data.yaml model="yolo11l.pt" epochs=80 imgsz=640

yolo task=pose mode=train data={dataset.location}/data.yaml model="yolov8x-pose.pt" batch=16 epochs=200 imgsz=640 mosaic=0.0 plots=True