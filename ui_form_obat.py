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
from PySide6.QtWidgets import (QApplication, QComboBox, QFormLayout, QHeaderView,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QTableWidget, QTableWidgetItem, QWidget)

class Ui_FormObat(object):
    def setupUi(self, FormObat):
        if not FormObat.objectName():
            FormObat.setObjectName(u"FormObat")
        FormObat.resize(740, 395)
        self.EditIdObat = QLineEdit(FormObat)
        self.EditIdObat.setObjectName(u"EditIdObat")
        self.EditIdObat.setGeometry(QRect(20, 20, 120, 25))
        self.EditKodeObat = QLineEdit(FormObat)
        self.EditKodeObat.setObjectName(u"EditKodeObat")
        self.EditKodeObat.setGeometry(QRect(160, 20, 121, 25))
        self.EditNamaObat = QLineEdit(FormObat)
        self.EditNamaObat.setObjectName(u"EditNamaObat")
        self.EditNamaObat.setGeometry(QRect(20, 60, 261, 25))
        self.EditSatuan = QLineEdit(FormObat)
        self.EditSatuan.setObjectName(u"EditSatuan")
        self.EditSatuan.setGeometry(QRect(20, 100, 120, 25))
        self.EditJumlah = QLineEdit(FormObat)
        self.EditJumlah.setObjectName(u"EditJumlah")
        self.EditJumlah.setGeometry(QRect(160, 100, 120, 25))
        self.BtnSimpan = QPushButton(FormObat)
        self.BtnSimpan.setObjectName(u"BtnSimpan")
        self.BtnSimpan.setGeometry(QRect(20, 150, 80, 30))
        self.BtnUbah = QPushButton(FormObat)
        self.BtnUbah.setObjectName(u"BtnUbah")
        self.BtnUbah.setGeometry(QRect(110, 150, 80, 30))
        self.BtnHapus = QPushButton(FormObat)
        self.BtnHapus.setObjectName(u"BtnHapus")
        self.BtnHapus.setGeometry(QRect(200, 150, 80, 30))
        self.lineCari = QLineEdit(FormObat)
        self.lineCari.setObjectName(u"lineCari")
        self.lineCari.setGeometry(QRect(340, 20, 391, 24))
        self.tblObat = QTableWidget(FormObat)
        if (self.tblObat.columnCount() < 5):
            self.tblObat.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tblObat.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tblObat.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tblObat.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tblObat.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tblObat.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tblObat.setObjectName(u"tblObat")
        self.tblObat.setGeometry(QRect(340, 50, 391, 141))
        self.formLayoutWidget = QWidget(FormObat)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(19, 230, 711, 131))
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

        self.jumlahLabel = QLabel(self.formLayoutWidget)
        self.jumlahLabel.setObjectName(u"jumlahLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.jumlahLabel)

        self.txtJumlah = QLineEdit(self.formLayoutWidget)
        self.txtJumlah.setObjectName(u"txtJumlah")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.txtJumlah)

        self.btnCetak = QPushButton(self.formLayoutWidget)
        self.btnCetak.setObjectName(u"btnCetak")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.btnCetak)


        self.retranslateUi(FormObat)

        QMetaObject.connectSlotsByName(FormObat)
    # setupUi

    def retranslateUi(self, FormObat):
        FormObat.setWindowTitle(QCoreApplication.translate("FormObat", u"Obat", None))
        self.EditIdObat.setPlaceholderText(QCoreApplication.translate("FormObat", u"ID Obat", None))
        self.EditKodeObat.setPlaceholderText(QCoreApplication.translate("FormObat", u"Kode Obat", None))
        self.EditNamaObat.setPlaceholderText(QCoreApplication.translate("FormObat", u"Nama Obat", None))
        self.EditSatuan.setPlaceholderText(QCoreApplication.translate("FormObat", u"Satuan", None))
        self.EditJumlah.setPlaceholderText(QCoreApplication.translate("FormObat", u"Jumlah", None))
        self.BtnSimpan.setText(QCoreApplication.translate("FormObat", u"Simpan", None))
        self.BtnUbah.setText(QCoreApplication.translate("FormObat", u"Ubah", None))
        self.BtnHapus.setText(QCoreApplication.translate("FormObat", u"Hapus", None))
        ___qtablewidgetitem = self.tblObat.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("FormObat", u"ID Obat", None));
        ___qtablewidgetitem1 = self.tblObat.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("FormObat", u"Kode Obat", None));
        ___qtablewidgetitem2 = self.tblObat.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("FormObat", u"Nama Obat", None));
        ___qtablewidgetitem3 = self.tblObat.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("FormObat", u"Satuan", None));
        ___qtablewidgetitem4 = self.tblObat.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("FormObat", u"Jumlah", None));
        self.filterDataLabel.setText(QCoreApplication.translate("FormObat", u"Filter Data", None))
        self.comboFilter.setItemText(0, QCoreApplication.translate("FormObat", u"Semua", None))
        self.comboFilter.setItemText(1, QCoreApplication.translate("FormObat", u"Jumlah", None))

        self.jumlahLabel.setText(QCoreApplication.translate("FormObat", u"Jumlah", None))
        self.btnCetak.setText(QCoreApplication.translate("FormObat", u"Cetak", None))
    # retranslateUi

