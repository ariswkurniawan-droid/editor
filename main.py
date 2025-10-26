
from PyQt5.QtCore import Qt
import os
from PyQt5.QtWidgets import QApplication, QWidget, QInputDialog
from PyQt5.QtWidgets import QFileDialog, QLabel, QPushButton, QListWidget, QHBoxLayout, QVBoxLayout
from PIL import Image
from PIL.ImageFilter import SHARPEN
from PyQt5.QtGui import QPixmap
app = QApplication([])
win = QWidget()
win.resize(700, 500)
win.setWindowTitle('Easy Editor')
lb_image = QLabel('Image')
btn_dir = QPushButton('Folder')
lw_files = QListWidget()

btn_left = QPushButton('Left')
btn_right = QPushButton('Right')
btn_flip = QPushButton('Mirror')
btn_sharp = QPushButton('Sharpness')
btn_bw = QPushButton('B/W')
btn_crop = QPushButton('Crop')
borakaka = QPushButton('karob')

row = QHBoxLayout()
col1 = QVBoxLayout()
col2 = QVBoxLayout()
col1.addWidget(btn_dir)
col1.addWidget(lw_files)
row_tools = QHBoxLayout()
row_tools.addWidget(btn_left)
row_tools.addWidget(btn_right)
row_tools.addWidget(btn_flip)
row_tools.addWidget(btn_sharp)
row_tools.addWidget(btn_bw)
row_tools.addWidget(btn_crop)
col2.addWidget(lb_image)
col2.addLayout(row_tools)
col2.addWidget(borakaka)

row.addLayout(col1, 20)
row.addLayout(col2, 80)
win.setLayout(row)

def filter(files, extensions):
    result = []
    for filename in files:
        for ext in extensions:
            if filename.endswith(ext): #if filename[-4:] in extension
                result.append(filename)
        return result

workdir = ''
def chooseWorkdir():
    global workdir
    workdir = QFileDialog.getExistingDirectory()

def showFilenamesList():
    extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg']
    chooseWorkdir()
    filenames = filter(os.listdir(workdir), extensions)
    lw_files.clear() # clearning the list before adding new files
    for filename in filenames:
        lw_files.addItem(filename)
btn_dir.clicked.connect(showFilenamesList)
class ImageProcessor():
    def __init__(self):
        self.image = None
        self.dir = None
        self.filename = None
        self.save_dir = 'Modified/'
    def loadImage(self, dir, filename):
        # When loading, remember the path and filename
        self.dir = dir
        self.filename = filename
        image_path = os.path.join(dir, filename)
        self.image = Image.open(image_path)
    def saveImage(self):
        # saves a copy of the file in a sub-folder
        path = os.path.join(self.dir, self.save_dir)
        if not(os.path.exists(path) or os.path.isdir(path)): #os.path.isdir(path) artinya mengecek apakah ini adalah sebuaua os.mkdir(path)
            os.mkdir(path)
        image_path = os.path.join(path, self.filename)
        self.image.save(image_path)

    def showImage(self, path):
        lb_image.hide() # ini akan menyembunyikan label
        pixmapimage = QPixmap(path)
        w, h = lb_image.width(), lb_image.height()
        pixmapimage = pixmapimage.scaled(w, h, Qt.KeepAspectRatio)
        lb_image.setPixmap(pixmapimage)
        lb_image.show()
    def do_bw(self):
        self.image = self.image.convert('L')
        self.saveImage()
        image_path = os.path.join(self.dir, self.save_dir, self.filename)
        self.showImage(image_path)  

    def do_left(self):
        self.image = self.image.transpose(Image.ROTATE_90)
        self.saveImage()
        image_path = os.path.join(workdir,self.save_dir,self.filename)
        self.showImage(image_path)

    def do_right(self):
        self.image = self.image.transpose(Image.ROTATE_270)
        self.saveImage()
        image_path = os.path.join(workdir,self.save_dir,self.filename)
        self.showImage(image_path)

    def do_flip(self):
        self.image = self.image.transpose(Image.FLIP_LEFT_RIGHT)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)

    def do_sharpen(self):
        self.image = self.image.filter(SHARPEN)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)

    def do_crop(self):
        x, ok1 = QInputDialog.getInt(win, 'Crop', 'Enter x coordinate:')
        y, ok2 = QInputDialog.getInt(win, 'Crop', 'Enter y coordinate:')
        w, ok3 = QInputDialog.getInt(win, 'Crop', 'Enter width:')
        h, ok4 = QInputDialog.getInt(win, 'Crop', 'Enter height:')
        if ok1 and ok2 and ok3 and ok4:
            self.image = self.image.crop((x,y,x + w, y + h))
            self.saveImage()
            image_path = os.path.join(workdir,self.save_dir, self.filename)
            self.showImage(image_path)

def showChosenImage():
    if lw_files.currentRow() >= 0:
        filename = lw_files.currentItem().text()
        workimage.loadImage(workdir, filename)
        image_path = os.path.join(workimage.dir, workimage.filename)
        workimage.showImage(image_path)

workimage = ImageProcessor()
lw_files.currentRowChanged.connect(showChosenImage)
btn_bw.clicked.connect(workimage.do_bw)
btn_left.clicked.connect(workimage.do_left)
btn_right.clicked.connect(workimage.do_right)
btn_sharp.clicked.connect(workimage.do_sharpen)
btn_flip.clicked.connect(workimage.do_flip)
btn_crop.clicked.connect(workimage.do_crop)

win.show()

app.exec()
































































































