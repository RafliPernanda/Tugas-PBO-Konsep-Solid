# Tanpa SOLID
class OrderProcessor:
    def process(self, order_type, amount):
        # Melanggar SRP: Menangani logika pajak & pembayaran sekaligus
        if order_type == "elektronik":
            amount += amount * 0.1
        elif order_type == "buku":
            amount += amount * 0.05

        # Melanggar OCP: Jika ada metode baru (misal: QRIS), harus ubah fungsi ini
        if order_type == "debit":
            print(f"Memproses debit sebesar {amount}")
        elif order_type == "credit":
            print(f"Memproses kredit sebesar {amount}")

        # Melanggar DIP: Bergantung langsung pada fungsi cetak spesifik
        with open("log.txt", "a") as f:
            f.write(f"Pembayaran {amount} berhasil\n")

# Masalah: Kaku, sulit dites, dan jika satu fitur rusak, semua bisa berantakan.

# Dengan SOLID
from abc import ABC, abstractmethod

# 1. SRP: Kelas ini khusus hanya untuk data pesanan
class Order:
    def __init__(self, items, amount):
        self.items = items
        self.amount = amount

# 2. OCP & LSP: Interface untuk metode pembayaran
# LSP: Semua sub-class (Bank/E-Wallet) bisa menggantikan induk tanpa merusak sistem
class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class CreditCard(PaymentMethod):
    def pay(self, amount):
        print(f"Membayar {amount} via Kartu Kredit")

class GoPay(PaymentMethod):
    def pay(self, amount):
        print(f"Membayar {amount} via GoPay")

# 3. ISP: Memisahkan interface agar kelas tidak dipaksa mengimplementasikan method yang tidak perlu
class Logger(ABC):
    @abstractmethod
    def log(self, message):
        pass

# 4. DIP: Processor tidak tergantung kelas konkret, tapi pada abstraksi (Logger & PaymentMethod)
class OrderProcessor:
    def __init__(self, payment_method: PaymentMethod, logger: Logger):
        self.payment_method = payment_method
        self.logger = logger

    def complete_order(self, order: Order):
        self.payment_method.pay(order.amount)
        self.logger.log(f"Transaksi {order.amount} selesai.")

# Implementasi Logger
class FileLogger(Logger):
    def log(self, message):
        print(f"[Log ke File]: {message}")

# --- Eksekusi ---
order = Order(["Laptop"], 15000000)
payment = GoPay() # Bisa diganti CreditCard() tanpa mengubah OrderProcessor
logger = FileLogger()

processor = OrderProcessor(payment, logger)
processor.complete_order(order)
