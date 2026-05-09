import sys
import cv2
# 加入路径，调用ai_model里的DINO
sys.path.append(".")
sys.path.append("./ai_model")

from ai_model.groundingdino.util.inference import load_model, predict

class DinoService:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.load_model()
        return cls._instance

    def load_model(self):
        # 🔥 路径指向 ai_model 里的模型和权重
        self.model = load_model(
            config_path="ai_model/groundingdino/config/GroundingDINO_SwinT_OGC.py",
            checkpoint_path="ai_model/weights/groundingdino_swint_ogc.pth",
            device="cpu"
        )
        print("✅ DINO 模型加载成功！")

    def detect(self, img_path, prompt):
        image = cv2.imread(img_path)
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        boxes, logits, phrases = predict(
            model=self.model, image=image_rgb, caption=prompt,
            box_threshold=0.3, device="cpu"
        )
        return {"boxes": boxes.tolist(), "scores": logits.tolist(), "labels": phrases}

dino_service = DinoService()