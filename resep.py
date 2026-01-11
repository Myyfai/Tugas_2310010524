from PySide6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud import crud_klinik

class ResepForm(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        file = QFile("form_resep.ui")
        file.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.form = loader.load(file, self)
        self.aksi = crud_klinik()
        file.close()

        # event
        self.form.BtnSimpan.clicked.connect(self.simpanResep)
        self.form.BtnUbah.clicked.connect(self.ubahResep)
        self.form.BtnHapus.clicked.connect(self.hapusResep)
        self.form.lineCari.textChanged.connect(self.cariDataResep)
        self.form.btnCetak.clicked.connect(self.laporanResep)

        self.tampilDataResep()

    def simpanResep(self):
        if not self.form.EditIdResep.text().strip():
            QMessageBox.information(None, "Informasi", "ID Resep belum diisi")
            self.form.EditIdResep.setFocus()
            return

        if not self.form.EditIdObatResep.text().strip():
            QMessageBox.information(None, "Informasi", "ID Obat belum diisi")
            self.form.EditIdObatResep.setFocus()
            return

        idr = self.form.EditIdResep.text()
        id_obat = self.form.EditIdObatResep.text()
        satuan = self.form.EditSatuanResep.text()
        jumlah = self.form.EditJumlahResep.text()
        dosis = self.form.EditDosisResep.text()

        self.aksi.tambahResep(idr, id_obat, satuan, jumlah, dosis)
        self.tampilDataResep()
        QMessageBox.information(None, "Informasi", "Data resep berhasil disimpan")


    def ubahResep(self):
        idr = self.form.EditIdResep.text()
        if not idr:
            QMessageBox.warning(None, "Peringatan", "Pilih data yang akan diubah")
            return

        id_obat = self.form.EditIdObatResep.text()
        satuan = self.form.EditSatuanResep.text()
        jumlah = self.form.EditJumlahResep.text()
        dosis = self.form.EditDosisResep.text()

        self.aksi.ubahResep(idr, id_obat, satuan, jumlah, dosis)
        self.tampilDataResep()
        QMessageBox.information(None, "Informasi", "Data resep berhasil diubah")


    def hapusResep(self):
        pesan = QMessageBox.information(
            None,
            "Informasi",
            "Apakah yakin menghapus data resep ini?",
            QMessageBox.Yes | QMessageBox.No
        )

        if pesan == QMessageBox.Yes:
            idr = self.form.EditIdResep.text()
            self.aksi.hapusResep(ido)
            self.tampilDataResep()

    def tampilDataResep(self):
        self.form.tblResep.setRowCount(0)
        data = self.aksi.dataResep()

        for i, row in enumerate(data):
            self.form.tblResep.insertRow(i)
            self.form.tblResep.setItem(i, 0, QTableWidgetItem(str(row["id_resep_obat"])))
            self.form.tblResep.setItem(i, 1, QTableWidgetItem(str(row["id_obat"])))
            self.form.tblResep.setItem(i, 2, QTableWidgetItem(str(row["satuan"])))
            self.form.tblResep.setItem(i, 3, QTableWidgetItem(str(row["jumlah"])))
            self.form.tblResep.setItem(i, 4, QTableWidgetItem(str(row["dosis"])))

    def cariDataResep(self):
        keyword = self.form.lineCari.text()
        self.form.tblResep.setRowCount(0)
        data = self.aksi.filterResep(keyword)

        for i, row in enumerate(data):
            self.form.tblResep.insertRow(i)
            self.form.tblResep.setItem(i, 0, QTableWidgetItem(str(row["id_resep_obat"])))
            self.form.tblResep.setItem(i, 1, QTableWidgetItem(str(row["id_obat"])))
            self.form.tblResep.setItem(i, 2, QTableWidgetItem(str(row["satuan"])))
            self.form.tblResep.setItem(i, 3, QTableWidgetItem(str(row["jumlah"])))
            self.form.tblResep.setItem(i, 4, QTableWidgetItem(str(row["dosis"])))

    def laporanResep(self):
        filter = self.form.comboFilter.currentText()

        if filter == "Semua":
            self.aksi.cetakResep()
        else:
            if not self.form.txtSatuan.text().strip():
                QMessageBox.warning(None, "Peringatan", "Isi satuan terlebih dahulu")
                return

            satuan = self.form.txtSatuan.text()
            self.aksi.cetakFilterResep(satuan)

