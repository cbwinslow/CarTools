import hashlib, random
random.seed(42)
CLASSES=[("dent",None),("scratch",None),("crack",None),("chip",None),("glass_shatter",None),("tire_wear",None),("stain_tear",None),("rust","surface"),("rust","perforation"),("mold_mildew_odor",None),("broken_missing_component","mirror"),("broken_missing_component","door_handle"),("broken_missing_component","wiper"),("broken_missing_component","lamp")]
PANELS=["HOOD","ROOF","TRUNK","DOOR_LF","DOOR_RF","DOOR_LR","DOOR_RR","FENDER_LF","FENDER_RF","BUMPER_F","BUMPER_R","WINDSHIELD"]
def mock_findings(photo_id:str, seed_hint:str=""):
    h=int(hashlib.sha256((photo_id+seed_hint).encode()).hexdigest(),16)
    rng=random.Random(h); n=rng.randint(0,3); out=[]
    for _ in range(n):
        t,sub=rng.choice(CLASSES)
        out.append({"photo_id":photo_id,"type":t,"subtype":sub,"panel":rng.choice(PANELS),"severity":rng.choice(["minor","moderate","severe"]),"confidence":round(rng.uniform(0.4,0.95),2),"bbox":[round(rng.uniform(0.1,0.7),2),round(rng.uniform(0.1,0.7),2),round(rng.uniform(0.1,0.3),2),round(rng.uniform(0.1,0.3),2)]})
    return out
