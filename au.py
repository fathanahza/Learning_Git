import random
import sys
from typing import List

MAX_ENERGY = 100


class Siswa:
    def __init__(self, nama: str):
        self.nama = nama
        self.energi = MAX_ENERGY
        self.pengetahuan = 0
        self.semester = 1
        self.nilai: List[int] = []

    def status(self) -> str:
        return (
            f"Nama: {self.nama}\n"
            f"Semester: {self.semester}\n"
            f"Energi: {self.energi}\n"
            f"Pengetahuan: {self.pengetahuan}\n"
            f"Rata-rata Nilai: {self.rata_rata_nilai():.2f}\n"
        )

    def rata_rata_nilai(self) -> float:
        return sum(self.nilai) / len(self.nilai) if self.nilai else 0.0


def clamp_energy(siswa: Siswa) -> None:
    siswa.energi = max(0, min(MAX_ENERGY, siswa.energi))


def acara_acak(siswa: Siswa) -> None:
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
    clamp_energy(siswa)


def belajar(siswa: Siswa) -> None:
    usaha = random.randint(5, 15)
    siswa.pengetahuan += usaha
    siswa.energi -= 10
    clamp_energy(siswa)
    print(f"Kamu belajar dan mendapatkan +{usaha} pengetahuan.")


def ikut_kelas(siswa: Siswa) -> None:
    gain = random.randint(1, 8)
    siswa.pengetahuan += gain
    siswa.energi -= 8
    clamp_energy(siswa)
    print(f"Mengikuti kelas memberi +{gain} pengetahuan.")


def istirahat(siswa: Siswa) -> None:
    recover = random.randint(10, 25)
    siswa.energi = min(MAX_ENERGY, siswa.energi + recover)
    print(f"Istirahat, energi bertambah +{recover}.")


def ujian_besar(siswa: Siswa) -> None:
    base = siswa.pengetahuan // 2
    skor = max(0, base + random.randint(-10, 20))
    skor = min(100, skor)
    siswa.nilai.append(skor)
    siswa.energi -= 25
    clamp_energy(siswa)
    print(f"Ujian besar selesai. Nilai: {skor:.0f}")


def simpan_perkembangan(siswa: Siswa) -> None:
    print("--- Ringkasan Semester ---")
    print(siswa.status())
    siswa.semester += 1
    # sedikit penyesuaian pengetahuan di akhir semester
    siswa.pengetahuan = max(0, siswa.pengetahuan - 5)


def main() -> None:
    print("Selamat datang di Game Sekolah sederhana!")
    nama = input("Masukkan nama siswa: ") or "Anonim"
    siswa = Siswa(nama)

    actions = {
        "1": lambda: print(siswa.status()),
        "2": lambda: ikut_kelas(siswa),
        "3": lambda: belajar(siswa),
        "4": lambda: istirahat(siswa),
        "5": lambda: ujian_besar(siswa),
        "6": lambda: acara_acak(siswa),
        "7": lambda: simpan_perkembangan(siswa),
    }

    menu = (
        "\nPilih aksi:\n"
        " 1) Status\n"
        " 2) Ikut Kelas\n"
        " 3) Belajar\n"
        " 4) Istirahat\n"
        " 5) Ujian Besar\n"
        " 6) Acara Acak\n"
        " 7) Akhiri Semester\n"
        " 0) Keluar"
    )

    while True:
        print(menu)
        pilih = input("Pilihan: ").strip()
        if pilih == "0":
            print("Terima kasih telah bermain.")
            if siswa.nilai:
                print(f"Nilai akhir: {siswa.nilai}")
            sys.exit(0)
        action = actions.get(pilih)
        if action:
            action()
        else:
            print("Pilihan tidak dikenal.")


if __name__ == "__main__":
    main()
