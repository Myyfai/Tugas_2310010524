# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form_pasien.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QLineEdit,
    QPushButton, QSizePolicy, QWidget)

class Ui_FormPasien(object):
    def setupUi(self, FormPasien):
        if not FormPasien.objectName():
            FormPasien.setObjectName(u"FormPasien")
        FormPasien.resize(500, 360)
        self.EditIdPasien = QLineEdit(FormPasien)
        self.EditIdPasien.setObjectName(u"EditIdPasien")
        self.EditIdPasien.setGeometry(QRect(20, 20, 120, 25))
        self.ComboJenisKelamin = QComboBox(FormPasien)
        self.ComboJenisKelamin.addItem("")
        self.ComboJenisKelamin.addItem("")
        self.ComboJenisKelamin.setObjectName(u"ComboJenisKelamin")
        self.ComboJenisKelamin.setGeometry(QRect(20, 60, 120, 25))
        self.EditNoTelepon = QLineEdit(FormPasien)
        self.EditNoTelepon.setObjectName(u"EditNoTelepon")
        self.EditNoTelepon.setGeometry(QRect(160, 60, 140, 25))
        self.EditJabatan = QLineEdit(FormPasien)
        self.EditJabatan.setObjectName(u"EditJabatan")
        self.EditJabatan.setGeometry(QRect(20, 100, 300, 25))
        self.EditUmur = QLineEdit(FormPasien)
        self.EditUmur.setObjectName(u"EditUmur")
        self.EditUmur.setGeometry(QRect(20, 140, 120, 25))
        self.BtnSimpan = QPushButton(FormPasien)
        self.BtnSimpan.setObjectName(u"BtnSimpan")
        self.BtnSimpan.setGeometry(QRect(30, 300, 80, 30))
        self.BtnUbah = QPushButton(FormPasien)
        self.BtnUbah.setObjectName(u"BtnUbah")
        self.BtnUbah.setGeometry(QRect(130, 300, 80, 30))
        self.BtnHapus = QPushButton(FormPasien)
        self.BtnHapus.setObjectName(u"BtnHapus")
        self.BtnHapus.setGeometry(QRect(230, 300, 80, 30))
        self.DateHariTanggal = QDateEdit(FormPasien)
        self.DateHariTanggal.setObjectName(u"DateHariTanggal")
        self.DateHariTanggal.setGeometry(QRect(160, 20, 110, 31))
        self.DateHariTanggal.setDateTime(QDateTime(QDate(2025, 11, 10), QTime(0, 0, 0)))
        self.DateHariTanggal.setDate(QDate(2025, 11, 10))

        self.retranslateUi(FormPasien)

        QMetaObject.connectSlotsByName(FormPasien)
    # setupUi

    def retranslateUi(self, FormPasien):
        FormPasien.setWindowTitle(QCoreApplication.translate("FormPasien", u"Data_Pasien", None))
        self.EditIdPasien.setPlaceholderText(QCoreApplication.translate("FormPasien", u"(auto)", None))
        self.ComboJenisKelamin.setItemText(0, QCoreApplication.translate("FormPasien", u"Laki-laki", None))
        self.ComboJenisKelamin.setItemText(1, QCoreApplication.translate("FormPasien", u"Perempuan", None))

        self.EditNoTelepon.setPlaceholderText(QCoreApplication.translate("FormPasien", u"No Telepon", None))
        self.EditJabatan.setPlaceholderText(QCoreApplication.translate("FormPasien", u"Jabatan", None))
        self.EditUmur.setPlaceholderText(QCoreApplication.translate("FormPasien", u"Umur", None))
        self.BtnSimpan.setText(QCoreApplication.translate("FormPasien", u"Simpan", None))
        self.BtnUbah.setText(QCoreApplication.translate("FormPasien", u"Ubah", None))
        self.BtnHapus.setText(QCoreApplication.translate("FormPasien", u"Hapus", None))
        self.DateHariTanggal.setDisplayFormat(QCoreApplication.translate("FormPasien", u"yyyy/MM/dd", None))
    # retranslateUi

