import os
import re
import shutil

def classify_tracklet(tracklet):
    # Extract the ID number
    id_match = re.search(r"trackletID_(\d+)", tracklet)
    if not id_match:
        return None, "Unknown"
    tracklet_id = int(id_match.group(1))

    # Extract the role string (after '=')
    role_part = tracklet.split('=', 1)[1].strip().lower()

    # Classify
    if "ball" in role_part:
        category = "0" # Ball
    elif "goalkeeper" in role_part:
        category = "1" # Goalkeeper
    elif "player" in role_part:
        category = "2" # Field player
    elif "referee" in role_part:
        category = "3" # Referee
    else:
        category = "-1" # Unknown category
    
    return str(tracklet_id), category


def make_datasets(data_dir, output_dir, mode='train'):
    """
    Create datasets by processing files in the specified data directory.
    
    Args:
        data_dir (str): Path to the directory containing input data files.
        output_dir (str): Path to the directory where processed datasets will be saved.
        mode (str): Mode of operation, e.g., 'train', 'test', or 'valid'. Defaults to 'train'.
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    if not os.path.exists(output_dir + "/" + mode):
        os.makedirs(output_dir + "/" + mode)
        
    if not os.path.exists(os.path.join(output_dir, mode, "images")):
        os.makedirs(os.path.join(output_dir, mode, "images"))
        
    
    labels = {}

    for dir in os.listdir(data_dir + "/" + mode):
        
        # Copying images to the output directory
        img_dir = os.path.join(data_dir, mode, dir, "img1")
        for img in os.listdir(img_dir):
            src_img_path = os.path.join(img_dir, img)
            dst_img_path = os.path.join(output_dir, mode, "images", dir + "-" + img)
            
            shutil.copyfile(src_img_path, dst_img_path)
        
        # Copying labels to the output directory
        label_file = os.path.join(data_dir, mode, dir, "gt", "gt.txt")
        gameinfo_file = os.path.join(data_dir, mode, dir, "gameinfo.ini")
        
        tracklets = []
        new_id = {}
        
        with open(gameinfo_file, 'r') as f:
            for line in f:
                if line.strip().startswith("trackletID_"):
                    tracklets.append(line.strip())
        
        for t in tracklets:
            tid, nid = classify_tracklet(t)
            new_id[tid] = nid
        
        # read the label file and modify the first column
        with open(label_file, 'r') as f:
            while True:
                lines = f.readline()[:-1]
                if not lines:
                    break
                parts = lines.split(',')
                
                parts[0] = dir + "-" + parts[0].zfill(6)
                
                parts[1] = new_id.get(parts[1], "-1")
                
                # Normalize the bounding box coordinates
                parts[2] = str(int(parts[2]) / 1920)
                parts[3] = str(int(parts[3]) / 1080)
                parts[4] = str(int(parts[4]) / 1920)
                parts[5] = str(int(parts[5]) / 1080)
                
                new_line = ' '.join(parts[1:6]) + '\n'
                if parts[0] in labels:
                    labels[parts[0]] += new_line
                else:
                    labels[parts[0]] = new_line
    
    if not os.path.exists(os.path.join(output_dir, mode, "labels")):
        os.makedirs(os.path.join(output_dir, mode, "labels"))

    for key in labels:
        with open(os.path.join(output_dir, mode, "labels", key + ".txt"), 'a') as f:
            f.write(labels[key])
            
    with open(os.path.join(output_dir, "data.yaml"), 'w') as f:
        f.write("train: ../train/images\n")
        f.write("val: ../valid/images\n")
        f.write("test: ../test/images\n")
        f.write("nc: 4\n")
        f.write("names: ['ball', 'goalkeeper', 'player', 'referee']\n")
        
if __name__ == "__main__":
    data_directory = "SoccerNet/tracking"
    output_directory = "datasets/SoccerDetection"
    make_datasets(data_directory, output_directory, mode='train')
    make_datasets(data_directory, output_directory, mode='test')
    make_datasets(data_directory, output_directory, mode='valid')
        