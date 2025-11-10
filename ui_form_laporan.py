# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form_laporan.ui'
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
from PySide6.QtWidgets import (QApplication, QLineEdit, QPushButton, QSizePolicy,
    QWidget)

class Ui_FormLaporan(object):
    def setupUi(self, FormLaporan):
        if not FormLaporan.objectName():
            FormLaporan.setObjectName(u"FormLaporan")
        FormLaporan.resize(500, 360)
        self.EditIdLaporan = QLineEdit(FormLaporan)
        self.EditIdLaporan.setObjectName(u"EditIdLaporan")
        self.EditIdLaporan.setGeometry(QRect(20, 20, 120, 25))
        self.EditIdObatLaporan = QLineEdit(FormLaporan)
        self.EditIdObatLaporan.setObjectName(u"EditIdObatLaporan")
        self.EditIdObatLaporan.setGeometry(QRect(160, 20, 140, 25))
        self.EditNamaObatLaporan = QLineEdit(FormLaporan)
        self.EditNamaObatLaporan.setObjectName(u"EditNamaObatLaporan")
        self.EditNamaObatLaporan.setGeometry(QRect(20, 60, 360, 25))
        self.EditStokAwal = QLineEdit(FormLaporan)
        self.EditStokAwal.setObjectName(u"EditStokAwal")
        self.EditStokAwal.setGeometry(QRect(20, 100, 120, 25))
        self.EditStokAkhir = QLineEdit(FormLaporan)
        self.EditStokAkhir.setObjectName(u"EditStokAkhir")
        self.EditStokAkhir.setGeometry(QRect(160, 100, 120, 25))
        self.EditStatusLaporan = QLineEdit(FormLaporan)
        self.EditStatusLaporan.setObjectName(u"EditStatusLaporan")
        self.EditStatusLaporan.setGeometry(QRect(20, 140, 300, 25))
        self.BtnSimpan = QPushButton(FormLaporan)
        self.BtnSimpan.setObjectName(u"BtnSimpan")
        self.BtnSimpan.setGeometry(QRect(30, 300, 80, 30))
        self.BtnHapus = QPushButton(FormLaporan)
        self.BtnHapus.setObjectName(u"BtnHapus")
        self.BtnHapus.setGeometry(QRect(270, 300, 80, 30))
        self.BtnUbah = QPushButton(FormLaporan)
        self.BtnUbah.setObjectName(u"BtnUbah")
        self.BtnUbah.setGeometry(QRect(150, 300, 80, 30))

        self.retranslateUi(FormLaporan)

        QMetaObject.connectSlotsByName(FormLaporan)
    # setupUi

    def retranslateUi(self, FormLaporan):
        FormLaporan.setWindowTitle(QCoreApplication.translate("FormLaporan", u"Laporan", None))
        self.EditIdLaporan.setPlaceholderText(QCoreApplication.translate("FormLaporan", u"(auto)", None))
        self.EditIdObatLaporan.setPlaceholderText(QCoreApplication.translate("FormLaporan", u"id_obat", None))
        self.EditNamaObatLaporan.setPlaceholderText(QCoreApplication.translate("FormLaporan", u"Nama Obat", None))
        self.EditStokAwal.setPlaceholderText(QCoreApplication.translate("FormLaporan", u"Stok Awal", None))
        self.EditStokAkhir.setPlaceholderText(QCoreApplication.translate("FormLaporan", u"Stok Akhir", None))
        self.EditStatusLaporan.setPlaceholderText(QCoreApplication.translate("FormLaporan", u"Status", None))
        self.BtnSimpan.setText(QCoreApplication.translate("FormLaporan", u"Simpan", None))
        self.BtnHapus.setText(QCoreApplication.translate("FormLaporan", u"Hapus", None))
        self.BtnUbah.setText(QCoreApplication.translate("FormLaporan", u"Ubah", None))
    # retranslateUi

