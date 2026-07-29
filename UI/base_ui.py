import cv2
import sys
import os
import torch
from PySide6.QtWidgets import QMainWindow, QApplication, QFileDialog
from PySide6.QtGui import QPixmap, QImage
from PySide6.QtCore import QTimer
import numpy as np
# from ui_ui import Ui_MainWindow #ui1
from ui2_ui import  Ui_MainWindow #ui2
from yolo import YOLO
from PIL import Image, ImageQt

def convert2QImage_v(img):
    return ImageQt.ImageQt(img)

def convert2QImage(img):
    height, width, channel = img.shape
    return QImage(img, width, height, width * channel, QImage.Format_RGB888)


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super(MainWindow, self).__init__()
        self.setupUi(self)
        self.bind_slots()
        self.model = YOLO()
        self.crop_number = 0
        self.folder_path = "../img_crop"
        self.save_folder = "../results"
        self.file_paths = self.get_image_files()
        # self.timer = QTimer()
        # self.timer.setInterval(1)

    def get_image_files(self):
        image_files = []
        for file_name in os.listdir(self.folder_path):
            if file_name.endswith('.png') or file_name.endswith('.jpg'):
                file_path = os.path.join(self.folder_path, file_name)
                image_files.append(file_path)
        return image_files

    def open_image(self):
        print("点击了检测图片！")
        # self.timer.stop()
        file_path = QFileDialog.getOpenFileName(self, dir="../VOCdevkit/VOC2007/JPEGImages",
                                                filter="*.jpg;*.png;*.jpeg")
        if file_path[0]:
            file_path = file_path[0]
            qimage = self.image_pred(file_path)
            self.input.setPixmap(QPixmap(file_path))
            self.output.setPixmap(QPixmap.fromImage(qimage))

    def image_pred(self, file_path):
        image = Image.open(file_path)
        results = self.model.detect_image(image)
        image = results
        return convert2QImage_v(image)

    def clear_save_directory(self):
        for file_name in os.listdir(self.save_folder):
            file_path = os.path.join(self.save_folder, file_name)
            try:
                if os.path.isfile(file_path):
                    os.unlink(file_path)
            except Exception as e:
                print(f"删除文件 {file_path} 时出错: {e}")

    # def image_save(self,file_path):
    #     save_path = "../img"
    #     new_filename = "检测结果"
    #     print("图片已保存到本地！")
    #     image = Image.open(file_path)
    #     results = self.model.detect_image(image)
    #     image = results
    #     image.save(os.path.join(save_path, new_filename))

    def image_save(self):
        if self.file_paths:
            file_path = self.file_paths[self.crop_number]
            print(f"Saving image: {file_path}")
            if file_path and isinstance(file_path, str) and os.path.isfile(file_path):
                try:
                    # 打开和处理图像
                    image = Image.open(file_path)
                    unique_filename = f"saved_image_{self.crop_number}_{len(os.listdir(self.save_folder))}.png"
                    save_path = os.path.join(self.save_folder, unique_filename)
                    image.save(save_path)
                    print(f"图片已保存到本地: {save_path}")
                except Exception as e:
                    print(f"保存图片时出错: {e}")
            else:
                print("无效的文件路径")

    def open_previous(self):
        print("上一张！")
        # self.crop_number -= 1
        # file_path = QFileDialog.getOpenFileName(self, dir="../img_crop/crop_" + str(self.crop_number) + ".png", filter="*.png")
        # if file_path[0]:
        #     file_path = file_path[0]
        #     self.image.setPixmap(QPixmap(file_path))
        if self.file_paths:
            self.crop_number = (self.crop_number - 1) % len(self.file_paths)
            file_path = self.file_paths[self.crop_number]
            self.image.setPixmap(QPixmap(file_path))


    def open_next(self):
        print("下一张！")
        # self.crop_number += 1
        # file_path = QFileDialog.getOpenFileName(self, dir="../img_crop/crop_" + str(self.crop_number) + ".png", filter="*.png")
        # if file_path[0]:
        #     file_path = file_path[0]
        #     self.image.setPixmap(QPixmap(file_path))
        if self.file_paths:
            self.crop_number = (self.crop_number + 1) % len(self.file_paths)
            file_path = self.file_paths[self.crop_number]
            self.image.setPixmap(QPixmap(file_path))

    def bind_slots(self):
        self.detect.clicked.connect(self.open_image)
        self.save.clicked.connect(self.image_save)
        self.previous.clicked.connect(self.open_previous)
        self.next.clicked.connect(self.open_next)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    app.exec()
