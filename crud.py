import mysql.connector

class crud_klinik:
    def __init__(self):
        self.koneksi = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            database='db_2310010524'
        )

    # ===== PASIEN =====
    def tambahPasien(self, idp, tgl, jk, telp, jab, umr):
        aksi = self.koneksi.cursor()
        aksi.execute("INSERT INTO data_pasien (id_pasien, hari_tanggal, jenis_kelamin, no_telepon, jabatan, umur) VALUES (%s,%s,%s,%s,%s,%s)",
                     (idp, tgl, jk, telp, jab, umr))
        self.koneksi.commit()
        aksi.close()

    def ubahPasien(self, idp, tgl, jk, telp, jab, umr):
        aksi = self.koneksi.cursor()
        aksi.execute("UPDATE data_pasien SET hari_tanggal=%s, jenis_kelamin=%s, no_telepon=%s, jabatan=%s, umur=%s WHERE id_pasien=%s",
                     (tgl, jk, telp, jab, umr, idp))
        self.koneksi.commit()
        aksi.close()

    def hapusPasien(self, idp):
        aksi = self.koneksi.cursor()
        aksi.execute("DELETE FROM data_pasien WHERE id_pasien=%s", (idp,))
        self.koneksi.commit()
        aksi.close()

    # ===== OBAT =====
    def tambahObat(self, ido, kd, nm, stn, jml):
        aksi = self.koneksi.cursor()
        aksi.execute("INSERT INTO obat (id_obat, kode_obat, nama_obat, satuan, jumlah) VALUES (%s,%s,%s,%s,%s)",
                     (ido, kd, nm, stn, jml))
        self.koneksi.commit()
        aksi.close()

    def ubahObat(self, ido, kd, nm, stn, jml):
        aksi = self.koneksi.cursor()
        aksi.execute("UPDATE obat SET kode_obat=%s, nama_obat=%s, satuan=%s, jumlah=%s WHERE id_obat=%s",
                     (kd, nm, stn, jml, ido))
        self.koneksi.commit()
        aksi.close()

    def hapusObat(self, ido):
        aksi = self.koneksi.cursor()
        aksi.execute("DELETE FROM obat WHERE id_obat=%s", (ido,))
        self.koneksi.commit()
        aksi.close()

    # ===== REKAM MEDIS =====
    def tambahRekam(self, idr, idp, kel, diag, tensi):
        aksi = self.koneksi.cursor()
        aksi.execute("INSERT INTO rekam_medis (id_rekam_medis, id_pasien, keluhan, diagnosa, tensi) VALUES (%s,%s,%s,%s,%s)",
                     (idr, idp, kel, diag, tensi))
        self.koneksi.commit()
        aksi.close()

    def ubahRekam(self, idr, idp, kel, diag, tensi):
        aksi = self.koneksi.cursor()
        aksi.execute("UPDATE rekam_medis SET id_pasien=%s, keluhan=%s, diagnosa=%s, tensi=%s WHERE id_rekam_medis=%s",
                     (idp, kel, diag, tensi, idr))
        self.koneksi.commit()
        aksi.close()

    def hapusRekam(self, idr):
        aksi = self.koneksi.cursor()
        aksi.execute("DELETE FROM rekam_medis WHERE id_rekam_medis=%s", (idr,))
        self.koneksi.commit()
        aksi.close()

    # ===== RESEP OBAT =====
    def tambahResep(self, idr, ido, stn, jml, dos):
        aksi = self.koneksi.cursor()
        aksi.execute("INSERT INTO resep_obat (id_resep_obat, id_obat, satuan, jumlah, dosis) VALUES (%s,%s,%s,%s,%s)",
                     (idr, ido, stn, jml, dos))
        self.koneksi.commit()
        aksi.close()

    def ubahResep(self, idr, ido, stn, jml, dos):
        aksi = self.koneksi.cursor()
        aksi.execute("UPDATE resep_obat SET id_obat=%s, satuan=%s, jumlah=%s, dosis=%s WHERE id_resep_obat=%s",
                     (ido, stn, jml, dos, idr))
        self.koneksi.commit()
        aksi.close()

    def hapusResep(self, idr):
        aksi = self.koneksi.cursor()
        aksi.execute("DELETE FROM resep_obat WHERE id_resep_obat=%s", (idr,))
        self.koneksi.commit()
        aksi.close()

    # ===== LAPORAN =====
    def tambahLaporan(self, idl, ido, nmo, awal, akhir, sts):
        aksi = self.koneksi.cursor()
        aksi.execute("INSERT INTO laporan (id_laporan, id_obat, nama_obat, stok_awal, stok_akhir, status) VALUES (%s,%s,%s,%s,%s,%s)",
                     (idl, ido, nmo, awal, akhir, sts))
        self.koneksi.commit()
        aksi.close()

    def ubahLaporan(self, idl, ido, nmo, awal, akhir, sts):
        aksi = self.koneksi.cursor()
        aksi.execute("UPDATE laporan SET id_obat=%s, nama_obat=%s, stok_awal=%s, stok_akhir=%s, status=%s WHERE id_laporan=%s",
                     (ido, nmo, awal, akhir, sts, idl))
        self.koneksi.commit()
        aksi.close()

    def hapusLaporan(self, idl):
        aksi = self.koneksi.cursor()
        aksi.execute("DELETE FROM laporan WHERE id_laporan=%s", (idl,))
        self.koneksi.commit()
        aksi.close()
