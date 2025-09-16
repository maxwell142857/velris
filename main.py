from ultralytics import YOLO
import cv2
import os
import shutil
from util.heic_converter import HeicConverter
import numpy as np
def detect_and_draw_boxes(
    input_path: str,
    output_path: str = "./output",
    target_name: str = "window",
    model_path: str = "yolov8x-oiv7.pt",
    # curtain_path:str = "./curtain/blind+.png"
    curtain_path:str ="./curtain/drapery_g.png"
):
    
    

    model = YOLO(model_path)
    # 找到 window 类别的 ID
    window_id = None
    for k, v in model.names.items():
        if v.lower() == "window":
            window_id = k
            break
    # results = model(input_path)
    results = model.predict(
        source=input_path,classes=[window_id],augment=True
    )

    
    image = cv2.imread(input_path)
    if image is None:
        raise FileNotFoundError(f"Image not found: {input_path}")

    boxes = results[0].boxes
    class_ids = boxes.cls.cpu().numpy()
    xyxy = boxes.xyxy.cpu().numpy()

    # 找到 target_id
    target_id = None
    for cls_id, name in model.names.items():
        if name.lower() == target_name.lower():
            target_id = cls_id
            break

    # 只保留面积最大的 window
    if target_id is not None:
        max_area = 0
        max_box = None

        for i, cid in enumerate(class_ids):
            if int(cid) == target_id:
                x1, y1, x2, y2 = map(int, xyxy[i])
                area = (x2 - x1) * (y2 - y1)
                if area > max_area:
                    max_area = area
                    max_box = (x1, y1, x2, y2)

        
        if max_box:
            # 画框的逻辑
            x1, y1, x2, y2 = max_box
            cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)
            # cv2.putText(image, target_name, (x1, y1 - 10),
            # cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

            x1, y1, x2, y2 = max_box
            win_w, win_h = x2 - x1, y2 - y1

            curtain = cv2.imread(curtain_path, cv2.IMREAD_UNCHANGED)
            if curtain is None:
                raise FileNotFoundError("Curtain image not found")

            # 分离 BGR 和 Alpha（若无 alpha 则认为全不透明）
            if curtain.shape[2] == 4:
                curtain_bgr = curtain[:, :, :3]
                curtain_a = curtain[:, :, 3]
            else:
                curtain_bgr = curtain
                curtain_a = np.full(curtain_bgr.shape[:2], 255, dtype=np.uint8)

            # 直接拉伸到目标窗户尺寸（非等比缩放，会改变比例）
            new_w = max(1, int(win_w))
            new_h = max(1, int(win_h))
            interp = cv2.INTER_LINEAR if (new_w > curtain_bgr.shape[1] or new_h > curtain_bgr.shape[0]) else cv2.INTER_AREA
            curtain_bgr = cv2.resize(curtain_bgr, (new_w, new_h), interpolation=interp)
            curtain_a   = cv2.resize(curtain_a,   (new_w, new_h), interpolation=interp)

            # 边界保护：窗户框与整图的交集
            H, W = image.shape[:2]
            xA, yA = max(0, x1), max(0, y1)
            xB, yB = min(W, x2), min(H, y2)
            if xA < xB and yA < yB:
                # 计算在“已拉伸窗帘图”中的对应区域
                cx1, cy1 = xA - x1, yA - y1
                cx2, cy2 = cx1 + (xB - xA), cy1 + (yB - yA)

                roi = image[yA:yB, xA:xB]
                c_bgr = curtain_bgr[cy1:cy2, cx1:cx2]
                c_a   = curtain_a[cy1:cy2, cx1:cx2].astype(np.float32) / 255.0
                c_a   = c_a[:, :, None]  # (h,w,1)

                blended = (c_a * c_bgr.astype(np.float32) + (1.0 - c_a) * roi.astype(np.float32)).astype(np.uint8)
                image[yA:yB, xA:xB] = blended

        cv2.imwrite(output_path, image)
        print(f"Saved output image to: {output_path}")
    else:
        print(f"'{target_name}' not found in model class names.")


def process_all_images_in_folder(input_folder="rooms", output_folder="output",curtain_path = "./curtain/dragery_g.png"):
    # clear output
    if os.path.exists(output_folder):
        shutil.rmtree(output_folder)  
    os.makedirs(output_folder, exist_ok=True)  

    

    supported_exts = {'.jpg', '.jpeg', '.png'}

    for filename in os.listdir(input_folder):
        ext = os.path.splitext(filename)[1].lower()
        if ext in supported_exts:
            input_path = os.path.join(input_folder, filename)
            output_path = os.path.join(output_folder, filename)
            detect_and_draw_boxes(input_path, output_path)

# convert heic to jpg
# converter = HeicConverter("rooms")
# converter.convert_all()

# process_all_images_in_folder()


# task1
process_all_images_in_folder("./show/task1","./show/task1/output","./show/dragery_g.png")

# task2
# process_all_images_in_folder("./show/task2","./show/task2/output","./show/blind.png")
