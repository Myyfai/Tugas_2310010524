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
from PySide6.QtWidgets import (QApplication, QLineEdit, QPushButton, QSizePolicy,
    QWidget)

class Ui_FormResep(object):
    def setupUi(self, FormResep):
        if not FormResep.objectName():
            FormResep.setObjectName(u"FormResep")
        FormResep.resize(500, 360)
        self.EditIdResep = QLineEdit(FormResep)
        self.EditIdResep.setObjectName(u"EditIdResep")
        self.EditIdResep.setGeometry(QRect(20, 20, 120, 25))
        self.EditIdObatResep = QLineEdit(FormResep)
        self.EditIdObatResep.setObjectName(u"EditIdObatResep")
        self.EditIdObatResep.setGeometry(QRect(160, 20, 140, 25))
        self.EditSatuanResep = QLineEdit(FormResep)
        self.EditSatuanResep.setObjectName(u"EditSatuanResep")
        self.EditSatuanResep.setGeometry(QRect(20, 60, 120, 25))
        self.EditJumlahResep = QLineEdit(FormResep)
        self.EditJumlahResep.setObjectName(u"EditJumlahResep")
        self.EditJumlahResep.setGeometry(QRect(160, 60, 120, 25))
        self.EditDosisResep = QLineEdit(FormResep)
        self.EditDosisResep.setObjectName(u"EditDosisResep")
        self.EditDosisResep.setGeometry(QRect(20, 100, 300, 25))
        self.BtnSimpan = QPushButton(FormResep)
        self.BtnSimpan.setObjectName(u"BtnSimpan")
        self.BtnSimpan.setGeometry(QRect(30, 300, 80, 30))
        self.BtnUbah = QPushButton(FormResep)
        self.BtnUbah.setObjectName(u"BtnUbah")
        self.BtnUbah.setGeometry(QRect(130, 300, 80, 30))
        self.BtnHapus = QPushButton(FormResep)
        self.BtnHapus.setObjectName(u"BtnHapus")
        self.BtnHapus.setGeometry(QRect(230, 300, 80, 30))

        self.retranslateUi(FormResep)

        QMetaObject.connectSlotsByName(FormResep)
    # setupUi

    def retranslateUi(self, FormResep):
        FormResep.setWindowTitle(QCoreApplication.translate("FormResep", u"Resep_Obat", None))
        self.EditIdResep.setPlaceholderText(QCoreApplication.translate("FormResep", u"(auto)", None))
        self.EditIdObatResep.setPlaceholderText(QCoreApplication.translate("FormResep", u"id_obat", None))
        self.EditSatuanResep.setPlaceholderText(QCoreApplication.translate("FormResep", u"Satuan", None))
        self.EditJumlahResep.setPlaceholderText(QCoreApplication.translate("FormResep", u"Jumlah", None))
        self.EditDosisResep.setPlaceholderText(QCoreApplication.translate("FormResep", u"Dosis", None))
        self.BtnSimpan.setText(QCoreApplication.translate("FormResep", u"Simpan", None))
        self.BtnUbah.setText(QCoreApplication.translate("FormResep", u"Ubah", None))
        self.BtnHapus.setText(QCoreApplication.translate("FormResep", u"Hapus", None))
    # retranslateUi

