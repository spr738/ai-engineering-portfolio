"""Optional inference with a user-supplied trained defect model."""
import argparse,json,time
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("weights")
    p.add_argument("image")
    a=p.parse_args()
    from ultralytics import YOLO
    model=YOLO(a.weights)
    start=time.perf_counter()
    result=model.predict(a.image,verbose=False)[0]
    boxes=[{"class":int(b.cls.item()),"confidence":float(b.conf.item()),"xyxy":b.xyxy[0].tolist()} for b in result.boxes]
    print(json.dumps({"seconds":time.perf_counter()-start,"boxes":boxes},indent=2))
