import os
import subprocess
import sys
import tempfile
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QFileDialog
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", ".."))
ALGORITHMS_DIR = os.path.join(ROOT_DIR, "src", "algorithms")
if ALGORITHMS_DIR not in sys.path:
    sys.path.insert(0, ALGORITHMS_DIR)

from operations import Operations

IMAGES_DIR = os.path.join(ROOT_DIR, "assets", "samples")
OUTPUT_PREVIEW_PATH = os.path.join(tempfile.gettempdir(), "ipt_converted_image.jpg")
_fname = ""


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1068, 842)
        MainWindow.setMinimumSize(QtCore.QSize(0, 0))
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(170, 150, 171, 16))
        self.label.setObjectName("label")
        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(850, 150, 171, 16))
        self.label_2.setObjectName("label_2")
        self.input_image = QtWidgets.QLabel(self.centralwidget)
        self.input_image.setGeometry(QtCore.QRect(10, 190, 47, 13))
        self.input_image.setText("")
        self.input_image.setObjectName("input_image")
        self.output_image = QtWidgets.QLabel(self.centralwidget)
        self.output_image.setGeometry(QtCore.QRect(700, 190, 47, 13))
        self.output_image.setText("")
        self.output_image.setObjectName("output_image")
        self.widget = QtWidgets.QWidget(self.centralwidget)
        self.widget.setGeometry(QtCore.QRect(430, 150, 181, 341))
        self.widget.setObjectName("widget")
        self.gridLayout = QtWidgets.QGridLayout(self.widget)
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.gridLayout.setObjectName("gridLayout")
        self.comboBox = QtWidgets.QComboBox(self.widget)
        self.comboBox.setObjectName("comboBox")
        self.gridLayout.addWidget(self.comboBox, 1, 0, 1, 1)
        self.textbox_varr2 = QtWidgets.QLineEdit(self.widget)
        self.textbox_varr2.setObjectName("textbox_varr2")
        self.gridLayout.addWidget(self.textbox_varr2, 3, 0, 1, 1)
        self.label_varr2 = QtWidgets.QLabel(self.widget)
        self.label_varr2.setMinimumSize(QtCore.QSize(0, 30))
        self.label_varr2.setObjectName("label_varr2")
        self.gridLayout.addWidget(self.label_varr2, 4, 0, 1, 1)
        self.textbox_varr1 = QtWidgets.QLineEdit(self.widget)
        self.textbox_varr1.setObjectName("textbox_varr1")
        self.gridLayout.addWidget(self.textbox_varr1, 5, 0, 1, 1)
        self.confirmFilter = QtWidgets.QPushButton(self.widget)
        self.confirmFilter.setObjectName("confirmFilter")
        self.gridLayout.addWidget(self.confirmFilter, 6, 0, 1, 1)
        self.uploadFile = QtWidgets.QPushButton(self.widget)
        self.uploadFile.setObjectName("uploadFile")
        self.gridLayout.addWidget(self.uploadFile, 0, 0, 1, 1)
        self.label_varr1 = QtWidgets.QLabel(self.widget)
        self.label_varr1.setMinimumSize(QtCore.QSize(0, 30))
        self.label_varr1.setObjectName("label_varr1")
        self.gridLayout.addWidget(self.label_varr1, 2, 0, 1, 1)
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 1068, 21))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)
        Operations.getComboboxItem(self)
        self.selected_item = "Siyah Beyaz'a çevir"
        self.perspektif_button = QtWidgets.QPushButton(self.centralwidget)
        self.perspektif_button.setObjectName("perspektif_button")
        self.perspektif_button.setText("Perspektif Düzenleme Ekranı")
        self.gridLayout.addWidget(self.perspektif_button, 7, 0, 1, 1)
        self.imgeArama_button = QtWidgets.QPushButton(self.centralwidget)
        self.imgeArama_button.setObjectName("imgeArama_button")
        self.imgeArama_button.setText("İmge Arama Ekranı")
        self.gridLayout.addWidget(self.imgeArama_button, 8, 0, 1, 1)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        self.uploadFile.clicked.connect(self.uploadFileButton)
        self.confirmFilter.clicked.connect(self.confirmFilterButton)
        self.comboBox.currentIndexChanged.connect(self.handle_combobox_selection)
        self.perspektif_button.clicked.connect(self.perspektif_button_click)
        self.imgeArama_button.clicked.connect(self.imgeArama_button_click)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Image Converter"))
        self.label.setText(_translate("MainWindow", "GİRİŞ GÖRÜNTÜSÜ"))
        self.label_2.setText(_translate("MainWindow", "ÇIKIŞ GÖRÜNTÜSÜ"))
        self.label_varr2.setText(_translate("MainWindow", "Girdi 2"))
        self.confirmFilter.setText(_translate("MainWindow", "Uygula"))
        self.uploadFile.setText(_translate("MainWindow", "Resim Yükle"))
        self.label_varr1.setText("Girdi Yok")
        self.label_varr2.setText("Girdi Yok")
        self.textbox_varr2.setEnabled(False)
        self.textbox_varr1.setEnabled(False)

    def perspektif_button_click(self):
        subprocess.Popen(
            [sys.executable, os.path.join(BASE_DIR, "perspective_window.py")],
            cwd=BASE_DIR,
        )

    def imgeArama_button_click(self):
        subprocess.Popen(
            [sys.executable, os.path.join(BASE_DIR, "template_search_window.py")],
            cwd=BASE_DIR,
        )

    def handle_combobox_selection(self):
        self.selected_item = self.comboBox.currentText()
        Operations.labelNameInputs(self=self, selected_item=self.selected_item)

    def show_image(self, file_path, label):
        pixmap = QtGui.QPixmap(file_path)
        pixmap = pixmap.scaled(
            QtCore.QSize(400, 406), QtCore.Qt.AspectRatioMode.KeepAspectRatio
        )
        label.setPixmap(pixmap)
        label.setScaledContents(True)
        label.setFixedSize(QtCore.QSize(400, 406))

    def uploadFileButton(self):
        try:
            start_dir = IMAGES_DIR if os.path.isdir(IMAGES_DIR) else BASE_DIR
            fname, _ = QFileDialog.getOpenFileName(
                None,
                "Resim Seç",
                start_dir,
                "Image files (*.jpg *.jpeg *.gif *.png *.bmp)",
            )
            global _fname
            if fname:
                _fname = fname
                self.show_image(fname, self.input_image)
        except Exception as error:
            self.output_image.setFixedSize(QtCore.QSize(400, 60))
            self.output_image.setText("Hata!!! => " + str(error))

    def confirmFilterButton(self):
        try:
            if not _fname:
                self.output_image.setFixedSize(QtCore.QSize(400, 60))
                self.output_image.setText("Lütfen önce bir resim yükleyin.")
                return
            self.output_image.setText("")
            converted_image = Operations.getSelectedItemToModel(
                self=self, selected_item=self.selected_item, file_name=_fname
            )
            converted_image.save(OUTPUT_PREVIEW_PATH)
            self.show_image(OUTPUT_PREVIEW_PATH, self.output_image)
        except Exception as error:
            self.output_image.setFixedSize(QtCore.QSize(400, 60))
            self.output_image.setText("Hata!!! => " + str(error))


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.setFixedSize(1200, 700)
    MainWindow.show()
    sys.exit(app.exec_())
