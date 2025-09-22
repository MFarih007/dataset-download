# !pip install roboflow
# !pip install SoccerNet --upgrade

from roboflow import Roboflow
from SoccerNet.Downloader import SoccerNetDownloader

# Player detection dataset from SoccerNet
mySoccerNetDownloader=SoccerNetDownloader(LocalDirectory="SoccerNet")
mySoccerNetDownloader.downloadDataTask(task="tracking", split=["train", "test", "challenge"])

# Player detection dataset from roboflow
rf = Roboflow(api_key="ROBOFLOW_API_KEY")
project = rf.workspace("roboflow-jvuqo").project("football-players-detection-3zvbc")
version = project.version(12)
dataset = version.download("yolov11")

# Keypoints detection dataset
rf = Roboflow(api_key="ROBOFLOW_API_KEY")
project = rf.workspace("football-v009d").project("6_folder")
version = project.version(3)
dataset = version.download("yolov8")
