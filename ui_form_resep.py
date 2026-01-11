# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form_resep.ui'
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

class Ui_FormResep(object):
    def setupUi(self, FormResep):
        if not FormResep.objectName():
            FormResep.setObjectName(u"FormResep")
        FormResep.resize(741, 368)
        self.EditIdResep = QLineEdit(FormResep)
        self.EditIdResep.setObjectName(u"EditIdResep")
        self.EditIdResep.setGeometry(QRect(20, 20, 120, 25))
        self.EditIdObatResep = QLineEdit(FormResep)
        self.EditIdObatResep.setObjectName(u"EditIdObatResep")
        self.EditIdObatResep.setGeometry(QRect(160, 20, 121, 25))
        self.EditSatuanResep = QLineEdit(FormResep)
        self.EditSatuanResep.setObjectName(u"EditSatuanResep")
        self.EditSatuanResep.setGeometry(QRect(20, 60, 120, 25))
        self.EditJumlahResep = QLineEdit(FormResep)
        self.EditJumlahResep.setObjectName(u"EditJumlahResep")
        self.EditJumlahResep.setGeometry(QRect(160, 60, 120, 25))
        self.EditDosisResep = QLineEdit(FormResep)
        self.EditDosisResep.setObjectName(u"EditDosisResep")
        self.EditDosisResep.setGeometry(QRect(20, 100, 261, 25))
        self.BtnSimpan = QPushButton(FormResep)
        self.BtnSimpan.setObjectName(u"BtnSimpan")
        self.BtnSimpan.setGeometry(QRect(20, 140, 80, 30))
        self.BtnUbah = QPushButton(FormResep)
        self.BtnUbah.setObjectName(u"BtnUbah")
        self.BtnUbah.setGeometry(QRect(110, 140, 80, 30))
        self.BtnHapus = QPushButton(FormResep)
        self.BtnHapus.setObjectName(u"BtnHapus")
        self.BtnHapus.setGeometry(QRect(200, 140, 80, 30))
        self.lineCari = QLineEdit(FormResep)
        self.lineCari.setObjectName(u"lineCari")
        self.lineCari.setGeometry(QRect(320, 20, 411, 24))
        self.tblResep = QTableWidget(FormResep)
        if (self.tblResep.columnCount() < 5):
            self.tblResep.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tblResep.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tblResep.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tblResep.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tblResep.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tblResep.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tblResep.setObjectName(u"tblResep")
        self.tblResep.setGeometry(QRect(320, 50, 411, 151))
        self.formLayoutWidget = QWidget(FormResep)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(20, 240, 721, 101))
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

        self.satuanLabel = QLabel(self.formLayoutWidget)
        self.satuanLabel.setObjectName(u"satuanLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.satuanLabel)

        self.txtSatuan = QLineEdit(self.formLayoutWidget)
        self.txtSatuan.setObjectName(u"txtSatuan")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.txtSatuan)

        self.btnCetak = QPushButton(self.formLayoutWidget)
        self.btnCetak.setObjectName(u"btnCetak")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.btnCetak)


        self.retranslateUi(FormResep)

        QMetaObject.connectSlotsByName(FormResep)
    # setupUi

    def retranslateUi(self, FormResep):
        FormResep.setWindowTitle(QCoreApplication.translate("FormResep", u"Resep_Obat", None))
        self.EditIdResep.setPlaceholderText(QCoreApplication.translate("FormResep", u"ID Resep Obat", None))
        self.EditIdObatResep.setPlaceholderText(QCoreApplication.translate("FormResep", u"ID Obat", None))
        self.EditSatuanResep.setPlaceholderText(QCoreApplication.translate("FormResep", u"Satuan", None))
        self.EditJumlahResep.setPlaceholderText(QCoreApplication.translate("FormResep", u"Jumlah", None))
        self.EditDosisResep.setPlaceholderText(QCoreApplication.translate("FormResep", u"Dosis", None))
        self.BtnSimpan.setText(QCoreApplication.translate("FormResep", u"Simpan", None))
        self.BtnUbah.setText(QCoreApplication.translate("FormResep", u"Ubah", None))
        self.BtnHapus.setText(QCoreApplication.translate("FormResep", u"Hapus", None))
        ___qtablewidgetitem = self.tblResep.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("FormResep", u"ID Resep Obat", None));
        ___qtablewidgetitem1 = self.tblResep.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("FormResep", u"ID Obat", None));
        ___qtablewidgetitem2 = self.tblResep.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("FormResep", u"Satuan", None));
        ___qtablewidgetitem3 = self.tblResep.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("FormResep", u"Jumlah", None));
        ___qtablewidgetitem4 = self.tblResep.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("FormResep", u"Dosis", None));
        self.filterDataLabel.setText(QCoreApplication.translate("FormResep", u"Filter data", None))
        self.comboFilter.setItemText(0, QCoreApplication.translate("FormResep", u"Semua", None))
        self.comboFilter.setItemText(1, QCoreApplication.translate("FormResep", u"Satuan", None))

        self.satuanLabel.setText(QCoreApplication.translate("FormResep", u"Satuan", None))
        self.btnCetak.setText(QCoreApplication.translate("FormResep", u"CETAK", None))
    # retranslateUi

