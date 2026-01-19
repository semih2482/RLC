import numpy as np
import matplotlib.pyplot as plt

# İstenen grafiği verebilsin diye R,L,C değerleri:
R = 2.0
L = 0.5
C = 0.1

dt = 0.001   # adım aralığı(sürekli zaman gibi olsun diye küçük)
T = 5.0      # toplam simülasyon süresi için 5 saniye yetiyor
N = int(T / dt) # adım(işlem) sayısı T/dt = 5000

t = np.linspace(0, T, N) # 0 ile T arasında N adımlık boş matris
x = np.zeros((N, 2)) # 2 sütun, 5000 satırdan oluşan boş matris
u = np.zeros(N) # 5000 elemanlı boş matris

u[:] = 12.0  #12V verilmesi

#Döngü ile her adımdaki durumu hesaplıyoruz
for k in range(N - 1):
    Vc = x[k, 0] #Tablonun k. satırına git, 0. sütundaki sayıya bak. Voltaj
    i  = x[k, 1] #Tablonun k. satırına git, 1. sütundaki sayıya bak. Akım
    Vin = u[k]

    # dVc/dt = i / C
    degisim_Vc = i / C

    # di/dt = (Vin - R*i - Vc) / L
    degisim_i = (Vin - R*i - Vc) / L

    #Euler Formülü: gelecek değer = şimdiki değer + (değişim*zaman)
    x[k+1, 0] = Vc + degisim_Vc * dt
    x[k+1, 1] = i  + degisim_i * dt


plt.figure()

# Voltaj grafiği
plt.subplot(2, 1, 1)
plt.plot(t, u, 'r--', label='Giriş (12V)')
plt.plot(t, x[:, 0], 'b', label='Kondansatör Voltajı')
plt.ylabel('Voltaj (V)')
plt.title('RLC Devresi Simülasyonu')
plt.legend()
plt.grid(True)

# Akım grafiği
plt.subplot(2, 1, 2)
plt.plot(t, x[:, 1], 'g', label='Akım')
plt.ylabel('Akım (A)')
plt.xlabel('Zaman (s)')
plt.grid(True)

plt.show()