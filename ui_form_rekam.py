# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form_rekam.ui'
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
    QTextEdit, QWidget)

class Ui_FormRekam(object):
    def setupUi(self, FormRekam):
        if not FormRekam.objectName():
            FormRekam.setObjectName(u"FormRekam")
        FormRekam.resize(500, 360)
        self.EditIdRekam = QLineEdit(FormRekam)
        self.EditIdRekam.setObjectName(u"EditIdRekam")
        self.EditIdRekam.setGeometry(QRect(20, 20, 120, 25))
        self.EditIdPasienRekam = QLineEdit(FormRekam)
        self.EditIdPasienRekam.setObjectName(u"EditIdPasienRekam")
        self.EditIdPasienRekam.setGeometry(QRect(160, 20, 140, 25))
        self.EditKeluhan = QTextEdit(FormRekam)
        self.EditKeluhan.setObjectName(u"EditKeluhan")
        self.EditKeluhan.setGeometry(QRect(20, 60, 440, 60))
        self.EditDiagnosa = QTextEdit(FormRekam)
        self.EditDiagnosa.setObjectName(u"EditDiagnosa")
        self.EditDiagnosa.setGeometry(QRect(20, 140, 440, 60))
        self.EditTensi = QLineEdit(FormRekam)
        self.EditTensi.setObjectName(u"EditTensi")
        self.EditTensi.setGeometry(QRect(20, 220, 200, 25))
        self.BtnSimpan = QPushButton(FormRekam)
        self.BtnSimpan.setObjectName(u"BtnSimpan")
        self.BtnSimpan.setGeometry(QRect(30, 300, 80, 30))
        self.BtnUbah = QPushButton(FormRekam)
        self.BtnUbah.setObjectName(u"BtnUbah")
        self.BtnUbah.setGeometry(QRect(130, 300, 80, 30))
        self.BtnHapus = QPushButton(FormRekam)
        self.BtnHapus.setObjectName(u"BtnHapus")
        self.BtnHapus.setGeometry(QRect(230, 300, 80, 30))

        self.retranslateUi(FormRekam)

        QMetaObject.connectSlotsByName(FormRekam)
    # setupUi

    def retranslateUi(self, FormRekam):
        FormRekam.setWindowTitle(QCoreApplication.translate("FormRekam", u"Rekam_Medis", None))
        self.EditIdRekam.setPlaceholderText(QCoreApplication.translate("FormRekam", u"(auto)", None))
        self.EditIdPasienRekam.setPlaceholderText(QCoreApplication.translate("FormRekam", u"id_pasien", None))
        self.EditKeluhan.setPlaceholderText(QCoreApplication.translate("FormRekam", u"Keluhan", None))
        self.EditDiagnosa.setPlaceholderText(QCoreApplication.translate("FormRekam", u"Diagnosa", None))
        self.EditTensi.setPlaceholderText(QCoreApplication.translate("FormRekam", u"Tensi", None))
        self.BtnSimpan.setText(QCoreApplication.translate("FormRekam", u"Simpan", None))
        self.BtnUbah.setText(QCoreApplication.translate("FormRekam", u"Ubah", None))
        self.BtnHapus.setText(QCoreApplication.translate("FormRekam", u"Hapus", None))
    # retranslateUi

