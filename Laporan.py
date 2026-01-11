from PySide6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud import crud_klinik

class LaporanForms(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        file = QFile("form_laporan.ui")
        file.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.form = loader.load(file, self)
        self.aksi = crud_klinik()
        file.close()

        # event
        self.form.BtnSimpan.clicked.connect(self.simpanLaporan)
        self.form.BtnUbah.clicked.connect(self.ubahLaporan)
        self.form.BtnHapus.clicked.connect(self.hapusLaporan)
        self.form.lineCari.textChanged.connect(self.cariDataLaporan)
        self.form.btnCetak.clicked.connect(self.laporanObat)

        self.tampilDataLaporan()


    def simpanLaporan(self):
        if not self.form.EditIdLaporan.text().strip():
            QMessageBox.information(None, "Informasi", "ID Laporan belum diisi")
            self.form.EditIdLaporan.setFocus()
            return

        if not self.form.EditIdObatLaporan.text().strip():
            QMessageBox.information(None, "Informasi", "ID Obat belum diisi")
            self.form.EditIdObatLaporan.setFocus()
            return

        idl = self.form.EditIdLaporan.text()
        id_obat = self.form.EditIdObatLaporan.text()
        nm = self.form.EditNamaObatLaporan.text()
        awal = int(self.form.EditStokAwal.text())
        akhir = int(self.form.EditStokAkhir.text())

        # status otomatis
        status = "Habis" if akhir == 0 else "Tersedia"

        self.aksi.tambahLaporan(idl, id_obat, nm, awal, akhir, status)
        self.tampilDataLaporan()
        QMessageBox.information(None, "Informasi", "Data laporan berhasil disimpan")


    def ubahLaporan(self):
        idl = self.form.EditIdLaporan.text()
        if not idl:
            QMessageBox.warning(None, "Peringatan", "Pilih data yang akan diubah")
            return

        id_obat = self.form.EditIdObatLaporan.text()
        nm = self.form.EditNamaObatLaporan.text()
        awal = int(self.form.EditStokAwal.text())
        akhir = int(self.form.EditStokAkhir.text())

        status = "Habis" if akhir == 0 else "Tersedia"

        self.aksi.ubahLaporan(idl, id_obat, nm, awal, akhir, status)
        self.tampilDataLaporan()
        QMessageBox.information(None, "Informasi", "Data laporan berhasil diubah")


    def hapusLaporan(self):
        pesan = QMessageBox.information(
            None,
            "Informasi",
            "Apakah yakin menghapus laporan ini?",
            QMessageBox.Yes | QMessageBox.No
        )

        if pesan == QMessageBox.Yes:
            idl = self.form.EditIdLaporan.text()
            self.aksi.hapusLaporan(idl)
            self.tampilDataLaporan()

    def tampilDataLaporan(self):
        self.form.tblLaporan.setRowCount(0)
        data = self.aksi.dataLaporan()

        for i, row in enumerate(data):
            self.form.tblLaporan.insertRow(i)
            self.form.tblLaporan.setItem(i, 0, QTableWidgetItem(str(row["id_laporan"])))
            self.form.tblLaporan.setItem(i, 1, QTableWidgetItem(str(row["id_obat"])))
            self.form.tblLaporan.setItem(i, 2, QTableWidgetItem(str(row["nama_obat"])))
            self.form.tblLaporan.setItem(i, 3, QTableWidgetItem(str(row["stok_awal"])))
            self.form.tblLaporan.setItem(i, 4, QTableWidgetItem(str(row["stok_akhir"])))
            self.form.tblLaporan.setItem(i, 5, QTableWidgetItem(str(row["status"])))

    def cariDataLaporan(self):
        keyword = self.form.lineCari.text()
        self.form.tblLaporan.setRowCount(0)
        data = self.aksi.filterLaporan(keyword)

        for i, row in enumerate(data):
            self.form.tblLaporan.insertRow(i)
            self.form.tblLaporan.setItem(i, 0, QTableWidgetItem(str(row["id_laporan"])))
            self.form.tblLaporan.setItem(i, 1, QTableWidgetItem(str(row["id_obat"])))
            self.form.tblLaporan.setItem(i, 2, QTableWidgetItem(str(row["nama_obat"])))
            self.form.tblLaporan.setItem(i, 3, QTableWidgetItem(str(row["stok_awal"])))
            self.form.tblLaporan.setItem(i, 4, QTableWidgetItem(str(row["stok_akhir"])))
            self.form.tblLaporan.setItem(i, 5, QTableWidgetItem(str(row["status"])))

    def laporanObat(self):
        filter = self.form.comboFilter.currentText()

        if filter == "Semua":
            self.aksi.cetakLaporan()
        else:
            status = self.form.txtStatus.text()
            if not status:
                QMessageBox.warning(None, "Peringatan", "Isi status terlebih dahulu")
                return
            self.aksi.cetakFilterLaporan(status)
