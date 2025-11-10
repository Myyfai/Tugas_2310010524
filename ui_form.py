# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QGridLayout, QPushButton, QSizePolicy,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(400, 260)
        self.gridLayout = QGridLayout(MainWindow)
        self.gridLayout.setObjectName(u"gridLayout")
        self.BtnPasien = QPushButton(MainWindow)
        self.BtnPasien.setObjectName(u"BtnPasien")

        self.gridLayout.addWidget(self.BtnPasien, 0, 0, 1, 1)

        self.BtnRekam = QPushButton(MainWindow)
        self.BtnRekam.setObjectName(u"BtnRekam")

        self.gridLayout.addWidget(self.BtnRekam, 0, 1, 1, 1)

        self.BtnObat = QPushButton(MainWindow)
        self.BtnObat.setObjectName(u"BtnObat")

        self.gridLayout.addWidget(self.BtnObat, 1, 0, 1, 1)

        self.BtnResep = QPushButton(MainWindow)
        self.BtnResep.setObjectName(u"BtnResep")

        self.gridLayout.addWidget(self.BtnResep, 1, 1, 1, 1)

        self.BtnLaporan = QPushButton(MainWindow)
        self.BtnLaporan.setObjectName(u"BtnLaporan")

        self.gridLayout.addWidget(self.BtnLaporan, 2, 0, 1, 2)


        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Klinik - Main Menu", None))
        self.BtnPasien.setText(QCoreApplication.translate("MainWindow", u"Data Pasien", None))
        self.BtnRekam.setText(QCoreApplication.translate("MainWindow", u"Rekam Medis", None))
        self.BtnObat.setText(QCoreApplication.translate("MainWindow", u"Obat", None))
        self.BtnResep.setText(QCoreApplication.translate("MainWindow", u"Resep Obat", None))
        self.BtnLaporan.setText(QCoreApplication.translate("MainWindow", u"Laporan", None))
    # retranslateUi

