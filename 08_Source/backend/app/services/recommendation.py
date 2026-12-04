"""Rekomendasi berbasis aturan. AI tidak menentukan prioritas."""

from dataclasses import dataclass
from datetime import date, timedelta

ACTIONS: dict[str, dict[str, object]] = {
    "PSY-01": {
        "title": "Tegaskan tujuan usaha",
        "actions": [
            "Tulis tujuan usaha untuk enam bulan ke depan dalam satu kalimat.",
            "Hubungkan tujuan itu dengan keputusan stok dan harga mingguan.",
            "Tinjau tujuan setiap akhir bulan.",
        ],
    },
    "PSY-02": {
        "title": "Uji kesesuaian bidang usaha",
        "actions": [
            "Bandingkan keahlian dan pengalaman Anda dengan kebutuhan pelanggan.",
            "Tanyakan alasan pembelian kepada lima pelanggan terakhir.",
            "Catat satu penyesuaian produk atau layanan dari hasilnya.",
        ],
    },
    "PSY-03": {
        "title": "Buat daftar risiko dan batas kerugian",
        "actions": [
            "Daftar tiga risiko usaha yang paling mungkin terjadi.",
            "Tetapkan batas kerugian untuk tiap risiko.",
            "Uji satu keputusan kecil dengan batas tersebut sebelum menambah modal.",
        ],
    },
    "PAS-01": {
        "title": "Lengkapi identitas merek",
        "actions": [
            "Tetapkan logo dan satu warna merek yang dipakai konsisten.",
            "Rapikan kemasan atau tampilan produk.",
            "Samakan nama, bio, dan kontak di semua kanal penjualan.",
        ],
    },
    "PAS-02": {
        "title": "Buka satu saluran penjualan tambahan",
        "actions": [
            "Pilih satu kanal baru yang paling dekat dengan pelanggan Anda.",
            "Siapkan katalog dan stok untuk kanal tersebut.",
            "Jalankan dua minggu, lalu catat jumlah pesanan dan kendalanya.",
        ],
    },
    "PAS-03": {
        "title": "Perluas cakupan pasar bertahap",
        "actions": [
            "Tetapkan satu wilayah perluasan terdekat.",
            "Ukur permintaan dari wilayah itu selama satu bulan.",
            "Siapkan pengiriman atau penyaluran sebelum menambah wilayah lain.",
        ],
    },
    "PAS-04": {
        "title": "Pasang kanal digital dasar",
        "actions": [
            "Aktifkan satu media sosial dengan jadwal unggah mingguan.",
            "Daftarkan produk di satu marketplace atau katalog digital.",
            "Sediakan satu metode pembayaran digital dan catat transaksinya.",
        ],
    },
    "PAS-05": {
        "title": "Cari peluang sub-kontrak masuk",
        "actions": [
            "Daftar tiga usaha besar yang membutuhkan produk Anda.",
            "Ajukan penawaran singkat berisi kapasitas, harga, dan jadwal.",
            "Catat tanggapan dan alasan penolakan untuk perbaikan berikutnya.",
        ],
    },
    "PAS-06": {
        "title": "Rapikan kesiapan sub-kontrak keluar",
        "actions": [
            "Tulis kapasitas produksi yang bisa dipenuhi per bulan.",
            "Tetapkan standar mutu dan cara pemeriksaannya.",
            "Siapkan contoh kontrak kerja sama yang sederhana.",
        ],
    },
    "PAS-07": {
        "title": "Riset tiga pesaing terdekat",
        "actions": [
            "Catat harga dan produk tiga pesaing terdekat.",
            "Bandingkan saluran penjualan dan cara mereka menjangkau pelanggan.",
            "Tentukan satu pembeda yang bisa Anda pertahankan.",
        ],
    },
    "PAS-08": {
        "title": "Ikuti satu pameran lokal",
        "actions": [
            "Pilih satu pameran yang sesuai jenis usaha dan anggaran.",
            "Siapkan stan, contoh produk, dan materi kontak.",
            "Tetapkan target jumlah kontak baru dan tindak lanjutnya.",
        ],
    },
    "PAS-09": {
        "title": "Pelajari syarat ekspor",
        "actions": [
            "Daftar dokumen dan standar produk yang diminta negara tujuan.",
            "Konsultasi ke instansi pembina ekspor setempat.",
            "Hitung biaya dan risiko sebelum menerima pesanan pertama.",
        ],
    },
    "INT-01": {
        "title": "Hitung kebutuhan tenaga kerja tetap",
        "actions": [
            "Daftar tugas harian yang paling banyak menyita waktu.",
            "Bandingkan beban itu dengan jumlah staf bergaji tetap saat ini.",
            "Pilih satu tugas untuk didelegasikan atau dilatih bulan ini.",
        ],
    },
    "INT-02": {
        "title": "Amankan sumber bahan baku",
        "actions": [
            "Catat dua pemasok untuk bahan utama beserta harga dan waktu kirim.",
            "Tetapkan stok minimum agar produksi tidak berhenti.",
            "Sepakati syarat pembayaran dan mutu secara tertulis.",
        ],
    },
    "INT-03": {
        "title": "Rapikan metode produksi",
        "actions": [
            "Tulis urutan langkah produksi dari bahan masuk sampai siap jual.",
            "Tetapkan satu titik pemeriksaan mutu di setiap langkah kunci.",
            "Catat waktu dan bahan terbuang selama satu minggu.",
        ],
    },
    "INT-04": {
        "title": "Jadwalkan pelatihan keterampilan",
        "actions": [
            "Pilih satu keterampilan yang paling menghambat produksi atau penjualan.",
            "Cari pelatihan gratis atau terjangkau dari instansi pembina.",
            "Ikuti satu pelatihan bulan ini dan catat perubahan kerjanya.",
        ],
    },
    "LIN-01": {
        "title": "Lengkapi legalitas dasar usaha",
        "actions": [
            "Periksa NIB, NPWP, dan izin lain yang berlaku untuk jenis usaha Anda.",
            "Daftar dokumen yang belum ada beserta cara mengurusnya.",
            "Ajukan satu dokumen yang paling mendesak bulan ini.",
        ],
    },
    "LIN-02": {
        "title": "Siapkan sertifikasi yang relevan",
        "actions": [
            "Tentukan sertifikasi yang diminta pelanggan atau mitra, misalnya PIRT atau halal.",
            "Catat biaya, syarat, dan waktu prosesnya.",
            "Mulai satu proses sertifikasi sebelum menambah pasar baru.",
        ],
    },
    "LIN-03": {
        "title": "Tertibkan dokumen perpajakan",
        "actions": [
            "Periksa NPWP dan jenis kewajiban pajak yang berlaku.",
            "Pisahkan catatan penjualan yang menjadi dasar perhitungan pajak.",
            "Konsultasi ke petugas pajak atau pendamping sebelum mengambil keputusan.",
        ],
    },
    "LIN-04": {
        "title": "Ikut satu organisasi usaha",
        "actions": [
            "Pilih satu koperasi, asosiasi, atau komunitas usaha yang relevan.",
            "Hadiri satu pertemuan untuk melihat akses pasar dan pelatihannya.",
            "Catat satu peluang yang bisa diikuti dalam tiga bulan.",
        ],
    },
    "LIN-05": {
        "title": "Kelola limbah usaha",
        "actions": [
            "Catat jenis dan jumlah limbah yang dihasilkan setiap hari.",
            "Pisahkan limbah yang bisa dijual, didaur ulang, atau dibuang.",
            "Sepakati satu cara pembuangan atau pengolahan yang aman.",
        ],
    },
    "LIN-06": {
        "title": "Hemat energi usaha",
        "actions": [
            "Catat pemakaian listrik dan air selama satu bulan.",
            "Ganti satu kebiasaan atau peralatan yang paling boros.",
            "Bandingkan tagihan bulan berikutnya dengan catatan awal.",
        ],
    },
    "KEU-01": {
        "title": "Tegaskan bentuk kepemilikan usaha",
        "actions": [
            "Tentukan apakah usaha dimiliki sendiri atau bersama pihak lain.",
            "Tulis peran dan hak masing-masing pemilik secara sederhana.",
            "Pisahkan harta usaha dari harta pribadi.",
        ],
    },
    "KEU-02": {
        "title": "Rencanakan pendanaan usaha",
        "actions": [
            "Daftar kebutuhan dana untuk tiga bulan ke depan.",
            "Bandingkan modal sendiri, pinjaman, dan program pembinaan.",
            "Hitung kemampuan bayar sebelum mengambil pinjaman.",
        ],
    },
    "KEU-03": {
        "title": "Pisahkan rekening usaha",
        "actions": [
            "Buka rekening khusus untuk pemasukan dan pengeluaran usaha.",
            "Pindahkan transaksi usaha yang masih bercampur dengan pribadi.",
            "Periksa saldo dan mutasi rekening setiap akhir minggu.",
        ],
    },
    "KEU-04": {
        "title": "Catat transaksi harian",
        "actions": [
            "Pilih satu buku atau aplikasi pencatatan yang mudah dipakai.",
            "Catat penjualan dan pengeluaran setiap hari.",
            "Cocokkan catatan dengan uang tunai dan rekening setiap minggu.",
        ],
    },
    "KEU-05": {
        "title": "Susun laporan keuangan sederhana",
        "actions": [
            "Buat catatan arus kas masuk dan keluar per bulan.",
            "Susun laba rugi sederhana dari penjualan dikurangi biaya.",
            "Daftar aset dan utang usaha pada akhir bulan.",
        ],
    },
    "KEU-06": {
        "title": "Digitalkan transaksi usaha",
        "actions": [
            "Pilih satu metode pembayaran digital yang dipakai pelanggan.",
            "Catat setiap transaksi digital ke pembukuan yang sama.",
            "Cocokkan penerimaan digital dengan mutasi rekening.",
        ],
    },
    "KEU-07": {
        "title": "Hitung omzet tahunan",
        "actions": [
            "Jumlahkan penjualan per bulan selama satu tahun.",
            "Pisahkan diskon, retur, dan penjualan yang belum dibayar.",
            "Tetapkan target omzet yang realistis untuk tahun berikutnya.",
        ],
    },
    "KEU-08": {
        "title": "Daftar aset usaha",
        "actions": [
            "Catat peralatan, kendaraan, dan stok yang dipakai usaha.",
            "Tulis nilai perolehan dan kondisi setiap aset.",
            "Periksa aset yang perlu diperbaiki atau diganti.",
        ],
    },
    "KEU-09": {
        "title": "Hitung laba bersih usaha",
        "actions": [
            "Kurangi penjualan dengan biaya bahan, operasional, dan gaji.",
            "Pisahkan penghasilan pemilik dari laba usaha.",
            "Tinjau laba bersih setiap bulan sebelum menambah biaya tetap.",
        ],
    },
}


@dataclass(frozen=True)
class CriterionScore:
    criterion_id: int
    code: str
    question: str
    dimension_name: str
    score: float
    order_no: int


@dataclass(frozen=True)
class MilestonePlan:
    order_no: int
    title: str
    description: str
    action_items: list[str]
    due_date: date


def build_plan(
    criteria: list[CriterionScore], scored_on: date, limit: int = 3
) -> list[MilestonePlan]:
    ordered = sorted(criteria, key=lambda item: (item.score, item.order_no))[:limit]
    plans: list[MilestonePlan] = []
    for index, item in enumerate(ordered):
        action = ACTIONS.get(item.code, {})
        title = str(action.get("title") or f"Perbaiki {item.code}")
        actions = list(action.get("actions") or ["Tinjau kriteria ini bersama pendamping."])
        description = (
            f"Skor {round(item.score, 2)} dari 100 pada {item.dimension_name}. "
            f"Kriteria: {item.question}"
        )
        plans.append(
            MilestonePlan(
                order_no=index + 1,
                title=title,
                description=description,
                action_items=actions,
                due_date=scored_on + timedelta(days=14 * (index + 1)),
            )
        )
    return plans


def build_summary(plan: list[MilestonePlan], dimension_names: list[str]) -> str:
    aspects = " dan ".join(dict.fromkeys(dimension_names))
    titles = ", ".join(item.title.lower() for item in plan)
    return f"Tiga langkah prioritas dari aspek {aspects}: {titles}."
