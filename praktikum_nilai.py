# 1. Impor library
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 2. Baca dataset CSV (pastikan file ada di folder proyek)
data = pd.read_csv('nilai_siswa.csv', sep=';')

# 3. Tampilkan 5 data pertama
print("=== 5 DATA PERTAMA ===")
print(data.head())

# 4. Informasi struktur data
print("\n=== INFO DATA ===")
print(data.info())

# 5. Statistik deskriptif
print("\n=== STATISTIK DESKRIPTIF ===")
print(data.describe())

# 6. Hitung rata-rata, median, dan modus nilai
print("\n=== RATA-RATA, MEDIAN, DAN MODUS ===")
print("Rata-rata:", data['Nilai'].mean())
print("Median:", data['Nilai'].median())
print("Modus:", data['Nilai'].mode()[0])

# 7. Tampilkan nilai per mata pelajaran
print("\n=== NILAI PER MATA PELAJARAN ===")
matematika = data[data['Matpel'] == 'Matematika']
print("Matematika:\n", matematika)

bindo = data[data['Matpel'] == 'Bahasa Indonesia']
print("\nBahasa Indonesia:\n", bindo)

bing = data[data['Matpel'] == 'Bahasa Inggris']
print("\nBahasa Inggris:\n", bing)

produktif = data[data['Matpel'] == 'Produktif']
print("\nProduktif:\n", produktif)

# 8. Nilai maksimum dan minimum per mapel
print("\n=== NILAI MAKSIMUM DAN MINIMUM PER MATA PELAJARAN ===")
print(data.groupby('Matpel')['Nilai'].agg(['max', 'min']))

# 9. Grafik batang rata-rata nilai per mapel
print("\n=== GRAFIK RATA-RATA NILAI PER MAPEL ===")
rata = data.groupby('Matpel')['Nilai'].mean()
rata.plot(kind='bar', color=['skyblue', 'lightgreen', 'salmon', 'orange'])
plt.title('Rata-Rata Nilai per Mapel')
plt.xlabel('Mata Pelajaran')
plt.ylabel('Nilai Rata-Rata')
plt.tight_layout()
plt.show()

# 10. Boxplot sebaran nilai per mapel
print("\n=== BOXPLOT SEBARAN NILAI PER MAPEL ===")
sns.boxplot(x='Matpel', y='Nilai', data=data, palette='Set2')
plt.title('Sebaran Nilai per Mata Pelajaran')
plt.tight_layout()
plt.show()

# 11. Analisis sederhana
print("\n=== ANALISIS RATA-RATA PER MAPEL ===")
rata_per_mapel = data.groupby('Matpel')['Nilai'].mean().reset_index()
print(rata_per_mapel)

print("\nMapel dengan rata-rata nilai tertinggi:",
      rata_per_mapel.loc[rata_per_mapel['Nilai'].idxmax(), 'Matpel'])

print("Mapel dengan rata-rata nilai terendah:",
      rata_per_mapel.loc[rata_per_mapel['Nilai'].idxmin(), 'Matpel'])
