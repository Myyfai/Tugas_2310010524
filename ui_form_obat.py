# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form_obat.ui'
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

class Ui_FormObat(object):
    def setupUi(self, FormObat):
        if not FormObat.objectName():
            FormObat.setObjectName(u"FormObat")
        FormObat.resize(500, 360)
        self.EditIdObat = QLineEdit(FormObat)
        self.EditIdObat.setObjectName(u"EditIdObat")
        self.EditIdObat.setGeometry(QRect(20, 20, 120, 25))
        self.EditKodeObat = QLineEdit(FormObat)
        self.EditKodeObat.setObjectName(u"EditKodeObat")
        self.EditKodeObat.setGeometry(QRect(160, 20, 200, 25))
        self.EditNamaObat = QLineEdit(FormObat)
        self.EditNamaObat.setObjectName(u"EditNamaObat")
        self.EditNamaObat.setGeometry(QRect(20, 60, 360, 25))
        self.EditSatuan = QLineEdit(FormObat)
        self.EditSatuan.setObjectName(u"EditSatuan")
        self.EditSatuan.setGeometry(QRect(20, 100, 120, 25))
        self.EditJumlah = QLineEdit(FormObat)
        self.EditJumlah.setObjectName(u"EditJumlah")
        self.EditJumlah.setGeometry(QRect(160, 100, 120, 25))
        self.BtnSimpan = QPushButton(FormObat)
        self.BtnSimpan.setObjectName(u"BtnSimpan")
        self.BtnSimpan.setGeometry(QRect(30, 300, 80, 30))
        self.BtnUbah = QPushButton(FormObat)
        self.BtnUbah.setObjectName(u"BtnUbah")
        self.BtnUbah.setGeometry(QRect(130, 300, 80, 30))
        self.BtnHapus = QPushButton(FormObat)
        self.BtnHapus.setObjectName(u"BtnHapus")
        self.BtnHapus.setGeometry(QRect(230, 300, 80, 30))

        self.retranslateUi(FormObat)

        QMetaObject.connectSlotsByName(FormObat)
    # setupUi

    def retranslateUi(self, FormObat):
        FormObat.setWindowTitle(QCoreApplication.translate("FormObat", u"Obat", None))
        self.EditIdObat.setPlaceholderText(QCoreApplication.translate("FormObat", u"(auto)", None))
        self.EditKodeObat.setPlaceholderText(QCoreApplication.translate("FormObat", u"Kode Obat", None))
        self.EditNamaObat.setPlaceholderText(QCoreApplication.translate("FormObat", u"Nama Obat", None))
        self.EditSatuan.setPlaceholderText(QCoreApplication.translate("FormObat", u"Satuan", None))
        self.EditJumlah.setPlaceholderText(QCoreApplication.translate("FormObat", u"Jumlah", None))
        self.BtnSimpan.setText(QCoreApplication.translate("FormObat", u"Simpan", None))
        self.BtnUbah.setText(QCoreApplication.translate("FormObat", u"Ubah", None))
        self.BtnHapus.setText(QCoreApplication.translate("FormObat", u"Hapus", None))
    # retranslateUi

