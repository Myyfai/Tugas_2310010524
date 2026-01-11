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
from PySide6.QtWidgets import (QApplication, QComboBox, QFormLayout, QHeaderView,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QTableWidget, QTableWidgetItem, QWidget)

class Ui_FormLaporan(object):
    def setupUi(self, FormLaporan):
        if not FormLaporan.objectName():
            FormLaporan.setObjectName(u"FormLaporan")
        FormLaporan.resize(736, 405)
        self.EditIdLaporan = QLineEdit(FormLaporan)
        self.EditIdLaporan.setObjectName(u"EditIdLaporan")
        self.EditIdLaporan.setGeometry(QRect(20, 20, 120, 25))
        self.EditIdObatLaporan = QLineEdit(FormLaporan)
        self.EditIdObatLaporan.setObjectName(u"EditIdObatLaporan")
        self.EditIdObatLaporan.setGeometry(QRect(160, 20, 140, 25))
        self.EditNamaObatLaporan = QLineEdit(FormLaporan)
        self.EditNamaObatLaporan.setObjectName(u"EditNamaObatLaporan")
        self.EditNamaObatLaporan.setGeometry(QRect(20, 60, 281, 25))
        self.EditStokAwal = QLineEdit(FormLaporan)
        self.EditStokAwal.setObjectName(u"EditStokAwal")
        self.EditStokAwal.setGeometry(QRect(20, 100, 120, 25))
        self.EditStokAkhir = QLineEdit(FormLaporan)
        self.EditStokAkhir.setObjectName(u"EditStokAkhir")
        self.EditStokAkhir.setGeometry(QRect(160, 100, 120, 25))
        self.EditStatusLaporan = QLineEdit(FormLaporan)
        self.EditStatusLaporan.setObjectName(u"EditStatusLaporan")
        self.EditStatusLaporan.setEnabled(False)
        self.EditStatusLaporan.setGeometry(QRect(20, 140, 281, 25))
        self.BtnSimpan = QPushButton(FormLaporan)
        self.BtnSimpan.setObjectName(u"BtnSimpan")
        self.BtnSimpan.setGeometry(QRect(20, 180, 80, 30))
        self.BtnHapus = QPushButton(FormLaporan)
        self.BtnHapus.setObjectName(u"BtnHapus")
        self.BtnHapus.setGeometry(QRect(220, 180, 80, 30))
        self.BtnUbah = QPushButton(FormLaporan)
        self.BtnUbah.setObjectName(u"BtnUbah")
        self.BtnUbah.setGeometry(QRect(120, 180, 80, 30))
        self.lineCari = QLineEdit(FormLaporan)
        self.lineCari.setObjectName(u"lineCari")
        self.lineCari.setGeometry(QRect(320, 20, 401, 24))
        self.tblLaporan = QTableWidget(FormLaporan)
        if (self.tblLaporan.columnCount() < 6):
            self.tblLaporan.setColumnCount(6)
        __qtablewidgetitem = QTableWidgetItem()
        self.tblLaporan.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tblLaporan.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tblLaporan.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tblLaporan.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tblLaporan.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tblLaporan.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        self.tblLaporan.setObjectName(u"tblLaporan")
        self.tblLaporan.setGeometry(QRect(320, 50, 401, 192))
        self.formLayoutWidget = QWidget(FormLaporan)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(20, 270, 701, 101))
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

        self.statusLabel = QLabel(self.formLayoutWidget)
        self.statusLabel.setObjectName(u"statusLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.statusLabel)

        self.txtStatus = QLineEdit(self.formLayoutWidget)
        self.txtStatus.setObjectName(u"txtStatus")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.txtStatus)

        self.btnCetak = QPushButton(self.formLayoutWidget)
        self.btnCetak.setObjectName(u"btnCetak")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.btnCetak)


        self.retranslateUi(FormLaporan)

        QMetaObject.connectSlotsByName(FormLaporan)
    # setupUi

    def retranslateUi(self, FormLaporan):
        FormLaporan.setWindowTitle(QCoreApplication.translate("FormLaporan", u"Laporan", None))
        self.EditIdLaporan.setPlaceholderText(QCoreApplication.translate("FormLaporan", u"ID Laporan", None))
        self.EditIdObatLaporan.setPlaceholderText(QCoreApplication.translate("FormLaporan", u"ID Obat", None))
        self.EditNamaObatLaporan.setPlaceholderText(QCoreApplication.translate("FormLaporan", u"Nama Obat", None))
        self.EditStokAwal.setPlaceholderText(QCoreApplication.translate("FormLaporan", u"Stok Awal", None))
        self.EditStokAkhir.setPlaceholderText(QCoreApplication.translate("FormLaporan", u"Stok Akhir", None))
        self.EditStatusLaporan.setPlaceholderText(QCoreApplication.translate("FormLaporan", u"Status/Habis", None))
        self.BtnSimpan.setText(QCoreApplication.translate("FormLaporan", u"Simpan", None))
        self.BtnHapus.setText(QCoreApplication.translate("FormLaporan", u"Hapus", None))
        self.BtnUbah.setText(QCoreApplication.translate("FormLaporan", u"Ubah", None))
        ___qtablewidgetitem = self.tblLaporan.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("FormLaporan", u"ID laporan", None));
        ___qtablewidgetitem1 = self.tblLaporan.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("FormLaporan", u"ID Obat", None));
        ___qtablewidgetitem2 = self.tblLaporan.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("FormLaporan", u"Nama Obat", None));
        ___qtablewidgetitem3 = self.tblLaporan.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("FormLaporan", u"Stok Awal", None));
        ___qtablewidgetitem4 = self.tblLaporan.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("FormLaporan", u"Stok Akhir", None));
        ___qtablewidgetitem5 = self.tblLaporan.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("FormLaporan", u"Status", None));
        self.filterDataLabel.setText(QCoreApplication.translate("FormLaporan", u"Filter Data", None))
        self.comboFilter.setItemText(0, QCoreApplication.translate("FormLaporan", u"Semua", None))
        self.comboFilter.setItemText(1, QCoreApplication.translate("FormLaporan", u"Status", None))

        self.statusLabel.setText(QCoreApplication.translate("FormLaporan", u"Status", None))
        self.btnCetak.setText(QCoreApplication.translate("FormLaporan", u"CETAK", None))
    # retranslateUi

