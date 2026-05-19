import random
import sys


class Siswa:
    def __init__(self, nama):
        self.nama = nama
        self.energi = 100
        self.pengetahuan = 0
        self.semester = 1
        self.nilai = []

    def status(self):
        return (
            f"Nama: {self.nama}\n"
            f"Semester: {self.semester}\n"
            f"Energi: {self.energi}\n"
            f"Pengetahuan: {self.pengetahuan}\n"
            f"Rata-rata Nilai: {self.rata_rata_nilai():.2f}\n"
        )

    def rata_rata_nilai(self):
        return sum(self.nilai) / len(self.nilai) if self.nilai else 0


def acara_acak(siswa: Siswa):
    kejadian = random.choice(["tenang", "ramai", "ujian_mendadak", "mimpi_bagus"])
    if kejadian == "tenang":
        siswa.pengetahuan += 2
        siswa.energi -= 5
        print("Hari tenang di sekolah. Belajar efektif.")
    elif kejadian == "ramai":
        siswa.energi -= 10
        print("Sekolah ramai, susah fokus.")
    elif kejadian == "ujian_mendadak":
        skor = max(0, siswa.pengetahuan + random.randint(-5, 10))
        siswa.nilai.append(min(100, skor))
        siswa.energi -= 15
        print(f"Ujian mendadak! Kamu mendapat nilai {siswa.nilai[-1]:.0f}.")
    elif kejadian == "mimpi_bagus":
        siswa.energi += 10
        print("Istirahat yang baik membuatmu semangat.")


def belajar(siswa: Siswa):
    usaha = random.randint(5, 15)
    siswa.pengetahuan += usaha
    siswa.energi -= 10
    print(f"Kamu belajar dan mendapatkan +{usaha} pengetahuan.")


def ikut_kelas(siswa: Siswa):
    gain = random.randint(1, 8)
    siswa.pengetahuan += gain
    siswa.energi -= 8
    print(f"Mengikuti kelas memberi +{gain} pengetahuan.")


def istirahat(siswa: Siswa):
    recover = random.randint(10, 25)
    siswa.energi = min(100, siswa.energi + recover)
    print(f"Istirahat, energi bertambah +{recover}.")


def ujian_besar(siswa: Siswa):
    base = siswa.pengetahuan // 2
    skor = max(0, base + random.randint(-10, 20))
    skor = min(100, skor)
    siswa.nilai.append(skor)
    siswa.energi -= 25
    print(f"Ujian besar selesai. Nilai: {skor:.0f}")


def simpan_perkembangan(siswa: Siswa):
    print("--- Ringkasan Semester ---")
    print(siswa.status())
    siswa.semester += 1
    # sedikit bonus di akhir semester
    siswa.pengetahuan = max(0, siswa.pengetahuan - 5)


def main():
    print("Selamat datang di Game Sekolah sederhana!")
    nama = input("Masukkan nama siswa: ") or "Anonim"
    siswa = Siswa(nama)

    while True:
        print("\nPilih aksi: 1) Status 2) Ikut Kelas 3) Belajar 4) Istirahat 5) Ujian Besar 6) Acara Acak 7) Akhiri Semester 0) Keluar")
        pilih = input("Pilihan: ")
        if pilih == "1":
            print(siswa.status())
        elif pilih == "2":
            ikut_kelas(siswa)
        elif pilih == "3":
            belajar(siswa)
        elif pilih == "4":
            istirahat(siswa)
        elif pilih == "5":
            ujian_besar(siswa)
        elif pilih == "6":
            acara_acak(siswa)
        elif pilih == "7":
            simpan_perkembangan(siswa)
        elif pilih == "0":
            print("Terima kasih telah bermain.")
            if siswa.nilai:
                print(f"Nilai akhir: {siswa.nilai}")
            sys.exit(0)
        else:
            print("Pilihan tidak dikenal.")


if __name__ == "__main__":
    main()
