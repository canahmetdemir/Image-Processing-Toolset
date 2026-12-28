import os
import sys
import tempfile
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QFileDialog
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", ".."))
ALGORITHMS_DIR = os.path.join(ROOT_DIR, "src", "algorithms")
if ALGORITHMS_DIR not in sys.path:
    sys.path.insert(0, ALGORITHMS_DIR)

from models import Models
from matplotlib import pyplot as plt

IMAGES_DIR = os.path.join(ROOT_DIR, "assets", "samples")
SEARCH_RESULT_PATH = os.path.join(tempfile.gettempdir(), "ipt_imge_search_result.jpg")
_fname = ""
_fname2 = ""

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(937, 704)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.verticalLayoutWidget = QtWidgets.QWidget(self.centralwidget)
        self.verticalLayoutWidget.setGeometry(QtCore.QRect(350, 80, 160, 141))
        self.verticalLayoutWidget.setObjectName("verticalLayoutWidget")
        self.verticalLayout = QtWidgets.QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout.setObjectName("verticalLayout")
        self.imgeBtn = QtWidgets.QPushButton(self.verticalLayoutWidget)
        self.imgeBtn.setObjectName("imgeBtn")
        self.verticalLayout.addWidget(self.imgeBtn)
        self.imge2Btn = QtWidgets.QPushButton(self.verticalLayoutWidget)
        self.imge2Btn.setObjectName("imge2Btn")
        self.verticalLayout.addWidget(self.imge2Btn)
        self.hesaplaBtn = QtWidgets.QPushButton(self.verticalLayoutWidget)
        self.hesaplaBtn.setObjectName("hesaplaBtn")
        self.verticalLayout.addWidget(self.hesaplaBtn)
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(90, 20, 121, 20))
        self.label.setObjectName("label")
        self.image1 = QtWidgets.QLabel(self.centralwidget)
        self.image1.setGeometry(QtCore.QRect(20, 50, 47, 13))
        self.image1.setText("")
        self.image1.setObjectName("image1")
        self.image2 = QtWidgets.QLabel(self.centralwidget)
        self.image2.setGeometry(QtCore.QRect(30, 330, 47, 13))
        self.image2.setText("")
        self.image2.setObjectName("image2")
        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(620, 20, 81, 16))
        self.label_2.setObjectName("label_2")
        self.output_image = QtWidgets.QLabel(self.centralwidget)
        self.output_image.setGeometry(QtCore.QRect(530, 50, 47, 13))
        self.output_image.setText("")
        self.output_image.setObjectName("output_image")
        self.label_3 = QtWidgets.QLabel(self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(360, 10, 201, 41))
        font = QtGui.QFont()
        font.setPointSize(20)
        self.label_3.setFont(font)
        self.label_3.setObjectName("label_3")
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 937, 21))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "İmge Arama"))
        self.imgeBtn.setText(_translate("MainWindow", "Ana Görüntü"))
        self.imge2Btn.setText(_translate("MainWindow", "Aranacak Görüntü"))
        self.hesaplaBtn.setText(_translate("MainWindow", "Hesapla"))
        self.label.setText(_translate("MainWindow", "Ana Görüntü"))
        self.label_2.setText(_translate("MainWindow", "Çıktı Görüntüsü"))
        self.label_3.setText(_translate("MainWindow", "İMGE ARAMA"))

        self.imgeBtn.clicked.connect(self.imgeBtn_click)
        self.imge2Btn.clicked.connect(self.imge2Btn_click)
        self.hesaplaBtn.clicked.connect(self.hesaplaBtn_click)

    def show_image(self,file_path,label):
        pixmap = QtGui.QPixmap(file_path)
    
        pixmap = pixmap.scaled(QtCore.QSize(250, 256),QtCore.Qt.AspectRatioMode.KeepAspectRatio)

        label.setPixmap(pixmap)
        
        label.setScaledContents(True)
        label.setFixedSize(QtCore.QSize(250, 256))
    
    def show_image2(self, file_path, label):
        pixmap = QtGui.QPixmap(file_path)
        label.setPixmap(pixmap)
        label.setScaledContents(True)
        label.setFixedSize(pixmap.size())
    
    def imgeBtn_click(self):
        try:
            start_dir = IMAGES_DIR if os.path.isdir(IMAGES_DIR) else BASE_DIR
            fname, _ = QFileDialog.getOpenFileName(
                None,
                "Ana Görüntü Seç",
                start_dir,
                "Image files (*.jpg *.jpeg *.gif *.png *.bmp)",
            )
            global _fname
            if fname:
                _fname = fname
                self.show_image(fname, self.image1)
        except Exception as error:
            self.output_image.setFixedSize(QtCore.QSize(400, 60))
            self.output_image.setText("Hata!!! => " + str(error))
    
    def imge2Btn_click(self):
        try:
            start_dir = IMAGES_DIR if os.path.isdir(IMAGES_DIR) else BASE_DIR
            fname2, _ = QFileDialog.getOpenFileName(
                None,
                "Aranacak Görüntü Seç",
                start_dir,
                "Image files (*.jpg *.jpeg *.gif *.png *.bmp)",
            )
            global _fname2
            if fname2:
                _fname2 = fname2
                self.show_image(fname2, self.image2)
        except Exception as error:
            self.output_image.setFixedSize(QtCore.QSize(400, 60))
            self.output_image.setText("Hata!!! => " + str(error))
    
    def hesaplaBtn_click(self):
        try:
            if not _fname or not _fname2:
                self.output_image.setFixedSize(QtCore.QSize(400, 60))
                self.output_image.setText("Lütfen hem ana görüntüyü hem de aranacak görüntüyü seçin.")
                return
            self.output_image.setText('')
            converted_image = Models.crossCorrelation(_fname, _fname2)

            threshold = 0.5
            denom = converted_image.max() - converted_image.min()
            if denom == 0:
                normalized_image = converted_image - converted_image.min()
            else:
                normalized_image = (converted_image - converted_image.min()) / denom

            highlighted_image = normalized_image.copy()
            highlighted_image[highlighted_image < threshold] = 1

            fig, ax = plt.subplots()
            im = ax.imshow(highlighted_image, cmap='viridis', interpolation='nearest', vmin=0, vmax=1)
            fig.colorbar(im, ax=ax)
            fig.savefig(SEARCH_RESULT_PATH, bbox_inches='tight')
            plt.close(fig)
            self.show_image2(SEARCH_RESULT_PATH, self.output_image)
        except Exception as error:
            self.output_image.setFixedSize(QtCore.QSize(400, 60))
            self.output_image.setText("Hata!!! => " + str(error))



if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.setFixedSize(1200,700)
    MainWindow.show()
    sys.exit(app.exec_())
