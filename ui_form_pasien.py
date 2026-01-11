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
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QFormLayout,
    QHeaderView, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QTableWidget, QTableWidgetItem, QWidget)

class Ui_FormPasien(object):
    def setupUi(self, FormPasien):
        if not FormPasien.objectName():
            FormPasien.setObjectName(u"FormPasien")
        FormPasien.resize(768, 428)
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
        self.EditNoTelepon.setGeometry(QRect(160, 60, 141, 25))
        self.EditJabatan = QLineEdit(FormPasien)
        self.EditJabatan.setObjectName(u"EditJabatan")
        self.EditJabatan.setGeometry(QRect(20, 100, 281, 25))
        self.EditUmur = QLineEdit(FormPasien)
        self.EditUmur.setObjectName(u"EditUmur")
        self.EditUmur.setGeometry(QRect(20, 140, 120, 25))
        self.BtnSimpan = QPushButton(FormPasien)
        self.BtnSimpan.setObjectName(u"BtnSimpan")
        self.BtnSimpan.setGeometry(QRect(20, 180, 80, 30))
        self.BtnUbah = QPushButton(FormPasien)
        self.BtnUbah.setObjectName(u"BtnUbah")
        self.BtnUbah.setGeometry(QRect(110, 180, 80, 30))
        self.BtnHapus = QPushButton(FormPasien)
        self.BtnHapus.setObjectName(u"BtnHapus")
        self.BtnHapus.setGeometry(QRect(200, 180, 80, 30))
        self.DateHariTanggal = QDateEdit(FormPasien)
        self.DateHariTanggal.setObjectName(u"DateHariTanggal")
        self.DateHariTanggal.setGeometry(QRect(160, 20, 110, 31))
        self.DateHariTanggal.setDateTime(QDateTime(QDate(2025, 11, 10), QTime(0, 0, 0)))
        self.DateHariTanggal.setDate(QDate(2025, 11, 10))
        self.lineCari = QLineEdit(FormPasien)
        self.lineCari.setObjectName(u"lineCari")
        self.lineCari.setGeometry(QRect(360, 20, 381, 24))
        self.tblPasien = QTableWidget(FormPasien)
        if (self.tblPasien.columnCount() < 6):
            self.tblPasien.setColumnCount(6)
        __qtablewidgetitem = QTableWidgetItem()
        self.tblPasien.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tblPasien.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tblPasien.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tblPasien.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tblPasien.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tblPasien.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        self.tblPasien.setObjectName(u"tblPasien")
        self.tblPasien.setGeometry(QRect(360, 50, 381, 161))
        self.formLayoutWidget = QWidget(FormPasien)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(20, 250, 721, 132))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.filterDataLabel = QLabel(self.formLayoutWidget)
        self.filterDataLabel.setObjectName(u"filterDataLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.filterDataLabel)

        self.btnCetak = QPushButton(self.formLayoutWidget)
        self.btnCetak.setObjectName(u"btnCetak")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.btnCetak)

        self.JenisKelaminlabel = QLabel(self.formLayoutWidget)
        self.JenisKelaminlabel.setObjectName(u"JenisKelaminlabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.JenisKelaminlabel)

        self.txtJenisKelamin = QLineEdit(self.formLayoutWidget)
        self.txtJenisKelamin.setObjectName(u"txtJenisKelamin")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.txtJenisKelamin)

        self.comboFilter = QComboBox(self.formLayoutWidget)
        self.comboFilter.addItem("")
        self.comboFilter.addItem("")
        self.comboFilter.setObjectName(u"comboFilter")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.comboFilter)


        self.retranslateUi(FormPasien)

        QMetaObject.connectSlotsByName(FormPasien)
    # setupUi

    def retranslateUi(self, FormPasien):
        FormPasien.setWindowTitle(QCoreApplication.translate("FormPasien", u"Data_Pasien", None))
        self.EditIdPasien.setText("")
        self.EditIdPasien.setPlaceholderText(QCoreApplication.translate("FormPasien", u"ID Pasien", None))
        self.ComboJenisKelamin.setItemText(0, QCoreApplication.translate("FormPasien", u"Laki-laki", None))
        self.ComboJenisKelamin.setItemText(1, QCoreApplication.translate("FormPasien", u"Perempuan", None))

        self.EditNoTelepon.setPlaceholderText(QCoreApplication.translate("FormPasien", u"No Telepon", None))
        self.EditJabatan.setPlaceholderText(QCoreApplication.translate("FormPasien", u"Jabatan", None))
        self.EditUmur.setPlaceholderText(QCoreApplication.translate("FormPasien", u"Umur", None))
        self.BtnSimpan.setText(QCoreApplication.translate("FormPasien", u"Simpan", None))
        self.BtnUbah.setText(QCoreApplication.translate("FormPasien", u"Ubah", None))
        self.BtnHapus.setText(QCoreApplication.translate("FormPasien", u"Hapus", None))
        self.DateHariTanggal.setDisplayFormat(QCoreApplication.translate("FormPasien", u"yyyy/MM/dd", None))
        ___qtablewidgetitem = self.tblPasien.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("FormPasien", u"ID Pasien", None));
        ___qtablewidgetitem1 = self.tblPasien.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("FormPasien", u"Tanggal", None));
        ___qtablewidgetitem2 = self.tblPasien.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("FormPasien", u"Jenis Kelamin", None));
        ___qtablewidgetitem3 = self.tblPasien.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("FormPasien", u"No Telepon", None));
        ___qtablewidgetitem4 = self.tblPasien.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("FormPasien", u"Jabatan", None));
        ___qtablewidgetitem5 = self.tblPasien.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("FormPasien", u"Umur", None));
        self.filterDataLabel.setText(QCoreApplication.translate("FormPasien", u"Filter Data", None))
        self.btnCetak.setText(QCoreApplication.translate("FormPasien", u"CETAK", None))
        self.JenisKelaminlabel.setText(QCoreApplication.translate("FormPasien", u"Jenis Kelamin", None))
        self.comboFilter.setItemText(0, QCoreApplication.translate("FormPasien", u"Semua", None))
        self.comboFilter.setItemText(1, QCoreApplication.translate("FormPasien", u"Jenis Kelamin", None))

    # retranslateUi

