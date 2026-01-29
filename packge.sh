sudo apt update && sudo apt upgrade -y
sudo reboot

sudo raspi-config

libcamera-hello


sudo apt install -y \
  python3-pip \
  python3-opencv \
  libatlas-base-dev \
  libjpeg-dev \
  libtiff5 \
  libopenjp2-7 \
  libavcodec-dev \
  libavformat-dev \
  libswscale-dev


python3 -c "import cv2; print(cv2.__version__)"


mkdir -p ~/yolo-client
cd ~/yolo-client


python3 -m venv venv
source venv/bin/activate

pip install --upgrade pip
pip install websocket-client numpy


nano pi_client.py


source venv/bin/activate
python pi_client.py



sudo apt install gstreamer1.0-tools \
                 gstreamer1.0-plugins-base \
                 gstreamer1.0-plugins-good


ping SERVER_IP