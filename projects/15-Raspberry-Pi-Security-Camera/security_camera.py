#!/usr/bin/env python3
"""Raspberry Pi security camera: motion detection with snapshot recording."""
import os, time, datetime
from gpiozero import MotionSensor
import picamera

OUTPUT = os.path.expanduser('~/security_captures')
os.makedirs(OUTPUT, exist_ok=True)
pir = MotionSensor(17)

with picamera.PiCamera() as camera:
    camera.resolution = (640, 480)
    camera.framerate = 20
    time.sleep(2)
    print('Security camera ready. Waiting for motion...')
    while True:
        pir.wait_for_motion()
        name = datetime.datetime.now().strftime('%Y%m%d_%H%M%S.jpg')
        path = os.path.join(OUTPUT, name)
        camera.capture(path)
        print('Motion detected -> saved', path)
        pir.wait_for_no_motion()
