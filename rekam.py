from PySide6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud import crud_klinik

class RekamForm(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        file = QFile("form_rekam.ui")
        file.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.form = loader.load(file, self)
        self.aksi = crud_klinik()
        file.close()

        # event
        self.form.BtnSimpan.clicked.connect(self.simpanRekam)
        self.form.BtnUbah.clicked.connect(self.ubahRekam)
        self.form.BtnHapus.clicked.connect(self.hapusRekam)
        self.form.lineCari.textChanged.connect(self.cariDataRekam)
        self.form.btnCetak.clicked.connect(self.laporanRekam)

        self.tampilDataRekam()


    def simpanRekam(self):
        if not self.form.EditIdRekam.text().strip():
            QMessageBox.information(None, "Informasi", "ID Rekam Medis belum diisi")
            self.form.EditIdRekam.setFocus()
            return

        if not self.form.EditIdPasienRekam.text().strip():
            QMessageBox.information(None, "Informasi", "ID Pasien belum diisi")
            self.form.EditIdPasienRekam.setFocus()
            return

        idr = self.form.EditIdRekam.text()
        id_pasien = self.form.EditIdPasienRekam.text()
        kel = self.form.EditKeluhan.toPlainText()
        diag = self.form.EditDiagnosa.toPlainText()
        ten = self.form.EditTensi.text()

        self.aksi.tambahRekam(idr, id_pasien, kel, diag, ten)
        self.tampilDataRekam()
        QMessageBox.information(None, "Informasi", "Data rekam medis berhasil disimpan")


    def ubahRekam(self):
        idr = self.form.EditIdRekam.text()
        if not idr:
            QMessageBox.warning(None, "Peringatan", "Pilih data yang akan diubah")
            return

        id_pasien = self.form.EditIdPasienRekam.text()
        kel = self.form.EditKeluhan.toPlainText()
        diag = self.form.EditDiagnosa.toPlainText()
        ten = self.form.EditTensi.text()

        self.aksi.ubahRekam(idr, id_pasien, kel, diag, ten)
        self.tampilDataRekam()
        QMessageBox.information(None, "Informasi", "Data rekam medis berhasil diubah")


    def hapusRekam(self):
        pesan = QMessageBox.information(
            None,
            "Informasi",
            "Apakah yakin menghapus data rekam medis ini?",
            QMessageBox.Yes | QMessageBox.No
        )

        if pesan == QMessageBox.Yes:
            idr = self.form.EditIdRekam.text()
            self.aksi.hapusRekam(idr)
            self.tampilDataRekam()

    def tampilDataRekam(self):
        self.form.tblRekam.setRowCount(0)
        data = self.aksi.dataRekam()

        for i, row in enumerate(data):
            self.form.tblRekam.insertRow(i)
            self.form.tblRekam.setItem(i, 0, QTableWidgetItem(str(row["id_rekam_medis"])))
            self.form.tblRekam.setItem(i, 1, QTableWidgetItem(str(row["id_pasien"])))
            self.form.tblRekam.setItem(i, 2, QTableWidgetItem(str(row["keluhan"])))
            self.form.tblRekam.setItem(i, 3, QTableWidgetItem(str(row["diagnosa"])))
            self.form.tblRekam.setItem(i, 4, QTableWidgetItem(str(row["tensi"])))

    def cariDataRekam(self):
        keyword = self.form.lineCari.text()
        self.form.tblRekam.setRowCount(0)
        data = self.aksi.filterRekam(keyword)

        for i, row in enumerate(data):
            self.form.tblRekam.insertRow(i)
            self.form.tblRekam.setItem(i, 0, QTableWidgetItem(str(row["id_rekam_medis"])))
            self.form.tblRekam.setItem(i, 1, QTableWidgetItem(str(row["id_pasien"])))
            self.form.tblRekam.setItem(i, 2, QTableWidgetItem(str(row["keluhan"])))
            self.form.tblRekam.setItem(i, 3, QTableWidgetItem(str(row["diagnosa"])))
            self.form.tblRekam.setItem(i, 4, QTableWidgetItem(str(row["tensi"])))

    def laporanRekam(self):
        filter = self.form.comboFilter.currentText()

        if filter == "Semua":
            self.aksi.cetakRekam()
        else:
            if not self.form.txtTensi.text().strip():
                QMessageBox.warning(None, "Peringatan", "Isi tensi terlebih dahulu")
                return

            tensi = self.form.txtTensi.text()
            self.aksi.cetakFilterRekam(tensi)
