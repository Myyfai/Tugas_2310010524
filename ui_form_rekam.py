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
from PySide6.QtWidgets import (QApplication, QComboBox, QFormLayout, QHeaderView,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QTableWidget, QTableWidgetItem, QTextEdit, QWidget)

class Ui_FormRekam(object):
    def setupUi(self, FormRekam):
        if not FormRekam.objectName():
            FormRekam.setObjectName(u"FormRekam")
        FormRekam.resize(733, 412)
        self.EditIdRekam = QLineEdit(FormRekam)
        self.EditIdRekam.setObjectName(u"EditIdRekam")
        self.EditIdRekam.setGeometry(QRect(20, 20, 120, 25))
        self.EditIdPasienRekam = QLineEdit(FormRekam)
        self.EditIdPasienRekam.setObjectName(u"EditIdPasienRekam")
        self.EditIdPasienRekam.setGeometry(QRect(160, 20, 141, 25))
        self.EditKeluhan = QTextEdit(FormRekam)
        self.EditKeluhan.setObjectName(u"EditKeluhan")
        self.EditKeluhan.setGeometry(QRect(20, 50, 281, 60))
        self.EditDiagnosa = QTextEdit(FormRekam)
        self.EditDiagnosa.setObjectName(u"EditDiagnosa")
        self.EditDiagnosa.setGeometry(QRect(20, 120, 281, 60))
        self.EditTensi = QLineEdit(FormRekam)
        self.EditTensi.setObjectName(u"EditTensi")
        self.EditTensi.setGeometry(QRect(20, 190, 281, 25))
        self.BtnSimpan = QPushButton(FormRekam)
        self.BtnSimpan.setObjectName(u"BtnSimpan")
        self.BtnSimpan.setGeometry(QRect(20, 230, 80, 30))
        self.BtnUbah = QPushButton(FormRekam)
        self.BtnUbah.setObjectName(u"BtnUbah")
        self.BtnUbah.setGeometry(QRect(120, 230, 80, 30))
        self.BtnHapus = QPushButton(FormRekam)
        self.BtnHapus.setObjectName(u"BtnHapus")
        self.BtnHapus.setGeometry(QRect(220, 230, 80, 30))
        self.lineCari = QLineEdit(FormRekam)
        self.lineCari.setObjectName(u"lineCari")
        self.lineCari.setGeometry(QRect(330, 20, 391, 24))
        self.tblRekam = QTableWidget(FormRekam)
        if (self.tblRekam.columnCount() < 5):
            self.tblRekam.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tblRekam.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tblRekam.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tblRekam.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tblRekam.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tblRekam.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tblRekam.setObjectName(u"tblRekam")
        self.tblRekam.setGeometry(QRect(330, 50, 391, 211))
        self.formLayoutWidget = QWidget(FormRekam)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(19, 290, 701, 101))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.filterDataLabel = QLabel(self.formLayoutWidget)
        self.filterDataLabel.setObjectName(u"filterDataLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.filterDataLabel)

        self.comboFilter = QComboBox(self.formLayoutWidget)
        self.comboFilter.addItem("")
        self.comboFilter.addItem("")
        self.comboFilter.setObjectName(u"comboFilter")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.comboFilter)

        self.keluhanLabel = QLabel(self.formLayoutWidget)
        self.keluhanLabel.setObjectName(u"keluhanLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.keluhanLabel)

        self.txtTensi = QLineEdit(self.formLayoutWidget)
        self.txtTensi.setObjectName(u"txtTensi")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.txtTensi)

        self.btnCetak = QPushButton(self.formLayoutWidget)
        self.btnCetak.setObjectName(u"btnCetak")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.btnCetak)


        self.retranslateUi(FormRekam)

        QMetaObject.connectSlotsByName(FormRekam)
    # setupUi

    def retranslateUi(self, FormRekam):
        FormRekam.setWindowTitle(QCoreApplication.translate("FormRekam", u"Rekam_Medis", None))
        self.EditIdRekam.setPlaceholderText(QCoreApplication.translate("FormRekam", u"ID Rekam Medis", None))
        self.EditIdPasienRekam.setPlaceholderText(QCoreApplication.translate("FormRekam", u"ID Pasien", None))
        self.EditKeluhan.setPlaceholderText(QCoreApplication.translate("FormRekam", u"Keluhan", None))
        self.EditDiagnosa.setPlaceholderText(QCoreApplication.translate("FormRekam", u"Diagnosa", None))
        self.EditTensi.setPlaceholderText(QCoreApplication.translate("FormRekam", u"Tensi", None))
        self.BtnSimpan.setText(QCoreApplication.translate("FormRekam", u"Simpan", None))
        self.BtnUbah.setText(QCoreApplication.translate("FormRekam", u"Ubah", None))
        self.BtnHapus.setText(QCoreApplication.translate("FormRekam", u"Hapus", None))
        ___qtablewidgetitem = self.tblRekam.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("FormRekam", u"ID Rekam Medis", None));
        ___qtablewidgetitem1 = self.tblRekam.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("FormRekam", u"ID Pasien", None));
        ___qtablewidgetitem2 = self.tblRekam.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("FormRekam", u"Keluhan", None));
        ___qtablewidgetitem3 = self.tblRekam.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("FormRekam", u"Diagnosa", None));
        ___qtablewidgetitem4 = self.tblRekam.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("FormRekam", u"Tensi", None));
        self.filterDataLabel.setText(QCoreApplication.translate("FormRekam", u"Filter Data", None))
        self.comboFilter.setItemText(0, QCoreApplication.translate("FormRekam", u"Semua", None))
        self.comboFilter.setItemText(1, QCoreApplication.translate("FormRekam", u"Tensi", None))

        self.keluhanLabel.setText(QCoreApplication.translate("FormRekam", u"Tensi", None))
        self.btnCetak.setText(QCoreApplication.translate("FormRekam", u"CETAK", None))
    # retranslateUi

