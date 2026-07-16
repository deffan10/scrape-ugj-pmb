import os

# Create workspace directories
os.makedirs("assets", exist_ok=True)

# Shared HTML Header & Footer Layout Template
def get_layout(title, page_id, main_content):
    return f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} - PMB UGJ</title>
  <meta name="description" content="Informasi Penerimaan Mahasiswa Baru Universitas Swadaya Gunung Jati (UGJ) Cirebon.">
  <link rel="icon" type="image/png" href="assets/logo-ugj.png">
  <link rel="stylesheet" href="style.css">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
  <script src="https://unpkg.com/vue@3/dist/vue.global.prod.js"></script>
</head>
<body id="page-{page_id}">

  <div id="app" v-cloak>
    <!-- Header / Navigation -->
    <header class="header">
      <div class="container nav-wrapper">
        <a href="index.html" class="logo-link" style="display: flex; align-items: center; gap: 0.5rem;">
          <img src="assets/logo-ugj.png" alt="UGJ Logo" class="logo-img">
          <span style="font-size: 1.25rem; color: var(--border); font-weight: 300; margin: 0 0.25rem;">|</span>
          <span class="logo-text" style="font-size: 1.1rem; color: var(--primary); font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; font-family: 'Outfit';">PMB</span>
        </a>
        
        <!-- Desktop Nav -->
        <nav class="nav-menu" :class="{{ open: isMobileMenuOpen }}">
          <div class="nav-item">
            <a href="index.html" class="nav-link">Beranda</a>
          </div>
          
          <!-- Dropdown: Tentang UGJ -->
          <div class="nav-item" :class="{{ active: activeMenuDropdown === 1 }}" @click="toggleDropdown(1)">
            <a href="javascript:void(0)" class="nav-link">
              Tentang UGJ <i class="fa-solid fa-chevron-down caret"></i>
            </a>
            <ul class="dropdown-menu">
              <li><a href="akreditasi.html" class="dropdown-link">Akreditasi Prodi</a></li>
              <li><a href="program-s1.html" class="dropdown-link">Program Sarjana (S1)</a></li>
              <li><a href="program-s2.html" class="dropdown-link">Sekolah Pascasarjana (S2)</a></li>
              <li><a href="https://rpl.ugj.ac.id" target="_blank" class="dropdown-link">RPL <i class="fa-solid fa-external-link" style="font-size:0.75rem;"></i></a></li>
              <li><a href="https://international.ugj.ac.id/" target="_blank" class="dropdown-link">Program Internasional <i class="fa-solid fa-external-link" style="font-size:0.75rem;"></i></a></li>
              <li><a href="fasilitas.html" class="dropdown-link">Fasilitas Kampus</a></li>
            </ul>
          </div>
          
          <!-- Dropdown: Informasi -->
          <div class="nav-item" :class="{{ active: activeMenuDropdown === 2 }}" @click="toggleDropdown(2)">
            <a href="javascript:void(0)" class="nav-link">
              Informasi <i class="fa-solid fa-chevron-down caret"></i>
            </a>
            <ul class="dropdown-menu">
              <li><a href="informasi-umum.html" class="dropdown-link">Informasi Umum</a></li>
              <li><a href="ods.html" class="dropdown-link">Layanan ODS</a></li>
              <li><a href="alur-pendaftaran.html" class="dropdown-link">Alur Pendaftaran</a></li>
              <li><a href="beasiswa.html" class="dropdown-link">Program Beasiswa</a></li>
              <li><a href="waspada-penipuan.html" class="dropdown-link">Waspada Penipuan</a></li>
              <li><a href="faq.html" class="dropdown-link">FAQ</a></li>
            </ul>
          </div>
          
          <div class="nav-item">
            <a href="beasiswa.html" class="nav-link">Beasiswa</a>
          </div>
          <div class="nav-item">
            <a href="kontak.html" class="nav-link">Kontak</a>
          </div>
        </nav>

        <!-- CTA Button -->
        <div class="header-cta">
          <a href="https://register.ugj.ac.id/" target="_blank" class="btn btn-primary">
            Pendaftaran <i class="fa-solid fa-user-plus"></i>
          </a>
        </div>

        <!-- Hamburger Icon -->
        <button class="hamburger" :class="{{ open: isMobileMenuOpen }}" @click="toggleMobileMenu">
          <span></span>
          <span></span>
          <span></span>
        </button>
      </div>
    </header>

    <!-- Main Content -->
    <main>
      {main_content}
    </main>

    <!-- Footer -->
    <footer class="footer">
      <div class="container footer-top">
        <div class="footer-brand">
          <h3>PMB UGJ</h3>
          <p>
            Portal Informasi Penerimaan Mahasiswa Baru Universitas Swadaya Gunung Jati (UGJ) Cirebon. Terakreditasi Unggul, membimbing mahasiswa menuju masa depan cemerlang.
          </p>
          <div class="social-links">
            <a href="https://www.tiktok.com/@pmb.ugj" target="_blank" class="social-btn">
              <i class="fa-brands fa-tiktok"></i> TikTok
            </a>
            <a href="https://www.instagram.com/pmb.ugj" target="_blank" class="social-btn">
              <i class="fa-brands fa-instagram"></i> Instagram
            </a>
          </div>
        </div>

        <div>
          <h4 class="footer-title">Lokasi Kampus</h4>
          <ul class="kampus-list">
            <li class="kampus-item">
              <a href="https://www.google.com/maps/place/Universitas+Swadaya+Gunung+Jati+(UGJ)" target="_blank">
                <span>Kampus I (Utama)</span> <i class="fa-solid fa-map-location-dot"></i>
              </a>
            </li>
            <li class="kampus-item">
              <a href="https://maps.app.goo.gl/Tc9mUY11dqJrRgTD8" target="_blank">
                <span>Kampus II</span> <i class="fa-solid fa-map-location-dot"></i>
              </a>
            </li>
            <li class="kampus-item">
              <a href="https://maps.app.goo.gl/kkEi7BNpS7Xpcx8z7" target="_blank">
                <span>Kampus III</span> <i class="fa-solid fa-map-location-dot"></i>
              </a>
            </li>
            <li class="kampus-item">
              <a href="https://maps.app.goo.gl/NNXtgsGQzN5T3x9Z8" target="_blank">
                <span>Kampus IV</span> <i class="fa-solid fa-map-location-dot"></i>
              </a>
            </li>
          </ul>
        </div>

        <div class="footer-contact">
          <h4 class="footer-title">Hubungi Kami</h4>
          <p>
            <span class="label">Alamat:</span><br>
            Kantor PMB Gedung Rektorat Lt. 1 Kampus Utama UGJ, Jl. Pemuda No. 32, Cirebon, Jawa Barat 45132.
          </p>
          <div class="footer-contact-actions">
            <a href="https://wa.me/6287820090101" target="_blank" class="btn btn-gold btn-sm">
              <i class="fa-brands fa-whatsapp"></i> Call Center I (WhatsApp)
            </a>
            <a href="https://wa.me/628112180101" target="_blank" class="btn btn-gold btn-sm">
              <i class="fa-brands fa-whatsapp"></i> Call Center II (WhatsApp)
            </a>
          </div>
        </div>
      </div>

      <div class="footer-bottom">
        <p>&copy; Hak Cipta 2026 - Biro Pemasaran dan Promosi Universitas Swadaya Gunung Jati. All Rights Reserved.</p>
      </div>
    </footer>
  </div>

  <script src="app.js"></script>
</body>
</html>
"""

# ==========================================
# 1. GENERATE index.html
# ==========================================
index_content = """
    <!-- Hero Section -->
    <section class="hero">
      <div class="container hero-grid">
        <div class="hero-content">
          <span class="badge badge-secondary" style="margin-bottom: 1rem;">PMB UGJ TA 2026/2027</span>
          <h1>Kuliah Cepat, Karier Hebat Bersama <span>UGJ Cirebon</span></h1>
          <p>
            Raih impian masa depan Anda di Universitas Swadaya Gunung Jati. Kampus terbaik dengan akreditasi UNGGUL, menyediakan program beasiswa melimpah, dan fasilitas belajar modern.
          </p>
          <div class="hero-ctas">
            <a href="https://register.ugj.ac.id/" target="_blank" class="btn btn-primary btn-lg">
              Daftar Online <i class="fa-solid fa-arrow-right-to-bracket"></i>
            </a>
            <a href="alur-pendaftaran.html" class="btn btn-secondary btn-lg">
              Unduh Brosur <i class="fa-solid fa-download"></i>
            </a>
          </div>
        </div>
        <div class="hero-image-wrapper">
          <img src="assets/banner.png" alt="PMB UGJ Banner" class="hero-image">
          <div class="hero-badge-float">
            <div class="icon">🏆</div>
            <div>
              <div class="title">Akreditasi Unggul</div>
              <div class="desc">PT Terbaik di Cirebon Raya</div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Jalur Pendaftaran Section -->
    <section class="section pathways-section" id="jalur">
      <div class="container">
        <div class="section-title">
          <h2>Jalur Pendaftaran</h2>
          <p>Pilih jalur masuk yang paling sesuai dengan kualifikasi akademik dan minat pendaftaran Anda.</p>
        </div>

        <!-- Pathway Tabs Grid -->
        <div class="pathways-tabs">
          <div v-for="path in pathways" :key="path.id" 
               class="pathway-tab" 
               :class="{ active: activePathId === path.id }"
               @click="selectPath(path.id)">
            <span class="icon">{{ path.icon }}</span>
            <span class="title">{{ path.title }}</span>
          </div>
        </div>

        <!-- Pathway Detail Panel -->
        <div class="pathway-panel" v-for="path in pathways" :key="'panel-' + path.id" v-show="activePathId === path.id">
          <div class="panel-header">
            <div class="panel-title-wrapper">
              <span class="panel-icon">{{ path.icon }}</span>
              <h3 class="panel-title">{{ path.title }}</h3>
            </div>
            <span class="badge badge-secondary">{{ path.badge }}</span>
          </div>
          <p class="panel-desc">{{ path.longDesc }}</p>
          <a href="https://register.ugj.ac.id/" target="_blank" class="btn btn-primary">
            Daftar Lewat Jalur Ini <i class="fa-solid fa-chevron-right"></i>
          </a>
        </div>
      </div>
    </section>

    <!-- Alur Pendaftaran Section -->
    <section class="section timeline-section">
      <div class="container">
        <div class="section-title">
          <h2>Alur Pendaftaran Online</h2>
          <p>Langkah mudah mendaftar kuliah di UGJ dari mana saja tanpa harus ribet.</p>
        </div>

        <div class="steps-grid">
          <div v-for="step in steps" :key="step.step" class="step-card">
            <div class="step-num">{{ step.step }}</div>
            <h3 class="step-title">{{ step.title }}</h3>
            <p class="step-desc">{{ step.desc }}</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Beasiswa Section -->
    <section class="section scholarship-section" id="beasiswa">
      <div class="container">
        <div class="section-title">
          <h2>Program Beasiswa UGJ</h2>
          <p>Kami berkomitmen mendukung pendidikan berkualitas untuk semua kalangan melalui berbagai opsi bantuan biaya kuliah.</p>
        </div>

        <div class="scholarships-grid">
          <div v-for="(sc, index) in scholarships" :key="index" class="scholarship-card">
            <h3 class="scholarship-title">{{ sc.title }}</h3>
            <p class="scholarship-desc">{{ sc.desc }}</p>
          </div>
        </div>

        <div style="text-align: center; margin-top: 3.5rem;">
          <a href="beasiswa.html" class="btn btn-secondary">
            Lihat Detail Persyaratan Beasiswa <i class="fa-solid fa-external-link"></i>
          </a>
        </div>
      </div>
    </section>

    <!-- FAQ Section -->
    <section class="section faq-section" id="faq">
      <div class="container">
        <div class="section-title">
          <h2>Tanya Jawab (FAQ)</h2>
          <p>Punya pertanyaan? Cek jawaban atas pertanyaan yang paling sering diajukan di bawah ini.</p>
        </div>

        <div class="faq-wrapper">
          <div v-for="(faq, index) in faqs" :key="index" 
               class="faq-item" 
               :class="{ active: faq.isOpen }"
               @click="toggleFaq(index)">
            <div class="faq-header">
              <span class="faq-question">{{ faq.question }}</span>
              <span class="faq-caret"><i class="fa-solid fa-chevron-down"></i></span>
            </div>
            <div class="faq-answer-wrapper">
              <div class="faq-answer">
                {{ faq.answer }}
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(get_layout("Home", "index", index_content))

# ==========================================
# 2. GENERATE akreditasi.html
# ==========================================
akreditasi_content = """
    <section class="section">
      <div class="container">
        <div class="section-title">
          <h2>Akreditasi Program Studi</h2>
          <p>Universitas Swadaya Gunung Jati Terakreditasi <strong>UNGGUL</strong> berdasarkan Surat Keputusan BAN-PT Nomor 2295/SK/BAN-PT/Ak/PT/V/2025.</p>
        </div>

        <!-- S1 Accreditation Table -->
        <h3 style="font-size: 1.5rem; margin: 2rem 0 1rem; color: var(--primary); border-bottom: 2px solid var(--primary); padding-bottom: 0.5rem;">Program Sarjana (S1)</h3>
        <div style="overflow-x: auto; background: var(--white); border-radius: var(--radius-md); box-shadow: var(--shadow-md); margin-bottom: 3rem;">
          <table style="width: 100%; border-collapse: collapse; text-align: left;">
            <thead>
              <tr style="background-color: var(--primary); color: var(--white);">
                <th style="padding: 1rem 1.5rem; font-family: 'Outfit';">Fakultas</th>
                <th style="padding: 1rem 1.5rem; font-family: 'Outfit';">Program Studi</th>
                <th style="padding: 1rem 1.5rem; font-family: 'Outfit';">Nomor SK BAN-PT</th>
                <th style="padding: 1rem 1.5rem; font-family: 'Outfit';">Akreditasi</th>
              </tr>
            </thead>
            <tbody>
              <!-- Hukum -->
              <tr style="border-bottom: 1px solid var(--border);">
                <td style="padding: 1rem 1.5rem; font-weight: 600;">Fakultas Hukum</td>
                <td style="padding: 1rem 1.5rem;">Ilmu Hukum</td>
                <td style="padding: 1rem 1.5rem;">4231/SK/BAN-PT/Ak.KP/S/V/2024</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge badge-primary">Unggul</span></td>
              </tr>
              <!-- Ekonomi -->
              <tr style="border-bottom: 1px solid var(--border); background-color: var(--bg);">
                <td rowspan="4" style="padding: 1rem 1.5rem; font-weight: 600; vertical-align: top;">Fakultas Ekonomi & Bisnis</td>
                <td style="padding: 1rem 1.5rem;">Manajemen</td>
                <td style="padding: 1rem 1.5rem;">1351/DE/A.5/AR.10/VII/2024</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge badge-secondary">Baik Sekali</span></td>
              </tr>
              <tr style="border-bottom: 1px solid var(--border); background-color: var(--bg);">
                <td style="padding: 1rem 1.5rem;">Akuntansi</td>
                <td style="padding: 1rem 1.5rem;">663/DE/A.5/AR.10/VIII/2023</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge badge-secondary">Baik Sekali</span></td>
              </tr>
              <tr style="border-bottom: 1px solid var(--border); background-color: var(--bg);">
                <td style="padding: 1rem 1.5rem;">Entrepreneurship</td>
                <td style="padding: 1rem 1.5rem;">640/DE/A.5/AR.11/IV/2025</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge" style="background-color:#e2e8f0; color:#334155;">Baik</span></td>
              </tr>
              <tr style="border-bottom: 1px solid var(--border); background-color: var(--bg);">
                <td style="padding: 1rem 1.5rem;">Bisnis Digital</td>
                <td style="padding: 1rem 1.5rem;">878/DE/A.5/AR.11/II/2026</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge" style="background-color:#e2e8f0; color:#334155;">Baik</span></td>
              </tr>
              <!-- FPS -->
              <tr style="border-bottom: 1px solid var(--border);">
                <td rowspan="6" style="padding: 1rem 1.5rem; font-weight: 600; vertical-align: top;">Fakultas Pendidikan & Sains</td>
                <td style="padding: 1rem 1.5rem;">Pend. Bahasa & Sastra Indonesia</td>
                <td style="padding: 1rem 1.5rem;">299/SK/LAMDIK/Ak/S/II/2026</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge badge-primary">Unggul</span></td>
              </tr>
              <tr style="border-bottom: 1px solid var(--border);">
                <td style="padding: 1rem 1.5rem;">Pend. Bahasa Inggris</td>
                <td style="padding: 1rem 1.5rem;">615/SK/LAMDIK/AK/S/VI/2024</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge badge-primary">Unggul</span></td>
              </tr>
              <tr style="border-bottom: 1px solid var(--border);">
                <td style="padding: 1rem 1.5rem;">Pend. Ekonomi</td>
                <td style="padding: 1rem 1.5rem;">1713/SK/LAMDIK/Ak/S/IX/2025</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge badge-primary">Unggul</span></td>
              </tr>
              <tr style="border-bottom: 1px solid var(--border);">
                <td style="padding: 1rem 1.5rem;">Pend. Matematika</td>
                <td style="padding: 1rem 1.5rem;">576/SK/LAMDIK/AK/S/V/2025</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge badge-primary">Unggul</span></td>
              </tr>
              <tr style="border-bottom: 1px solid var(--border);">
                <td style="padding: 1rem 1.5rem;">Pend. Guru Sekolah Dasar (PGSD)</td>
                <td style="padding: 1rem 1.5rem;">813/SK/LAMDIK/AK/S/VIII/2024</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge badge-primary">Unggul</span></td>
              </tr>
              <tr style="border-bottom: 1px solid var(--border);">
                <td style="padding: 1rem 1.5rem;">Profesi Guru (PPG)</td>
                <td style="padding: 1rem 1.5rem;">4144/SK/BAN-PT/Ak-PNB/PP/X/2023</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge" style="background-color:#e2e8f0; color:#334155;">B</span></td>
              </tr>
              <!-- Fisip -->
              <tr style="border-bottom: 1px solid var(--border); background-color: var(--bg);">
                <td rowspan="3" style="padding: 1rem 1.5rem; font-weight: 600; vertical-align: top;">Fakultas Ilmu Sosial & Politik</td>
                <td style="padding: 1rem 1.5rem;">Administrasi Publik</td>
                <td style="padding: 1rem 1.5rem;">6544/SK/BAN-PT/Ak.KP/S/XI/2024</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge badge-primary">Unggul</span></td>
              </tr>
              <tr style="border-bottom: 1px solid var(--border); background-color: var(--bg);">
                <td style="padding: 1rem 1.5rem;">Ilmu Komunikasi</td>
                <td style="padding: 1rem 1.5rem;">8442/SK/BAN-PT/Ak.KP/S/XII/2025</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge badge-secondary">Baik Sekali</span></td>
              </tr>
              <tr style="border-bottom: 1px solid var(--border); background-color: var(--bg);">
                <td style="padding: 1rem 1.5rem;">Desain Komunikasi Visual (DKV)</td>
                <td style="padding: 1rem 1.5rem;">6926/SK/BAN-PT/Ak.P/S/XI/2024</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge" style="background-color:#e2e8f0; color:#334155;">Baik</span></td>
              </tr>
              <!-- Pertanian -->
              <tr style="border-bottom: 1px solid var(--border);">
                <td rowspan="2" style="padding: 1rem 1.5rem; font-weight: 600; vertical-align: top;">Fakultas Pertanian</td>
                <td style="padding: 1rem 1.5rem;">Agroteknologi</td>
                <td style="padding: 1rem 1.5rem;">7902/SK/BAN-PT/PEPA-Ppj/S/X/2025</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge badge-secondary">Baik Sekali</span></td>
              </tr>
              <tr style="border-bottom: 1px solid var(--border);">
                <td style="padding: 1rem 1.5rem;">Agribisnis</td>
                <td style="padding: 1rem 1.5rem;">7460/SK/BAN-PT/Ak.Ppj/S/IX/2025</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge badge-primary">Unggul</span></td>
              </tr>
              <!-- Teknik -->
              <tr style="border-bottom: 1px solid var(--border); background-color: var(--bg);">
                <td rowspan="4" style="padding: 1rem 1.5rem; font-weight: 600; vertical-align: top;">Fakultas Teknik</td>
                <td style="padding: 1rem 1.5rem;">Teknik Sipil</td>
                <td style="padding: 1rem 1.5rem;">0120/SK/LAM Teknik/AS/IV/2025</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge badge-secondary">Baik Sekali</span></td>
              </tr>
              <tr style="border-bottom: 1px solid var(--border); background-color: var(--bg);">
                <td style="padding: 1rem 1.5rem;">Teknik Elektro</td>
                <td style="padding: 1rem 1.5rem;">4143/SK/BAN-PT/Ak-PNB/S/X/2023</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge" style="background-color:#e2e8f0; color:#334155;">Baik</span></td>
              </tr>
              <tr style="border-bottom: 1px solid var(--border); background-color: var(--bg);">
                <td style="padding: 1rem 1.5rem;">Perencanaan Wilayah & Kota</td>
                <td style="padding: 1rem 1.5rem;">372/SK/BAN-PT/Ak/S/II/2024</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge" style="background-color:#e2e8f0; color:#334155;">Baik</span></td>
              </tr>
              <tr style="border-bottom: 1px solid var(--border); background-color: var(--bg);">
                <td style="padding: 1rem 1.5rem;">Informatika</td>
                <td style="padding: 1rem 1.5rem;">062/SK/LAM-INFOKOM/Ak.Min/S/V/2025</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge" style="background-color:#e2e8f0; color:#334155;">Baik</span></td>
              </tr>
              <!-- Kedokteran -->
              <tr style="border-bottom: 1px solid var(--border);">
                <td rowspan="2" style="padding: 1rem 1.5rem; font-weight: 600; vertical-align: top;">Fakultas Kedokteran</td>
                <td style="padding: 1rem 1.5rem;">Kedokteran</td>
                <td style="padding: 1rem 1.5rem;">0928/LAM-PTKes/Akr/Sar/X/2025</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge badge-primary">Unggul</span></td>
              </tr>
              <tr style="border-bottom: 1px solid var(--border);">
                <td style="padding: 1rem 1.5rem;">Profesi Dokter</td>
                <td style="padding: 1rem 1.5rem;">0929/LAM-PTKes/Akr/Pro/X/2025</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge badge-primary">Unggul</span></td>
              </tr>
            </tbody>
          </table>
        </div>

        <!-- S2 Accreditation Table -->
        <h3 style="font-size: 1.5rem; margin: 2rem 0 1rem; color: var(--primary); border-bottom: 2px solid var(--primary); padding-bottom: 0.5rem;">Program Pascasarjana (S2 & S3)</h3>
        <div style="overflow-x: auto; background: var(--white); border-radius: var(--radius-md); box-shadow: var(--shadow-md);">
          <table style="width: 100%; border-collapse: collapse; text-align: left;">
            <thead>
              <tr style="background-color: var(--primary); color: var(--white);">
                <th style="padding: 1rem 1.5rem; font-family: 'Outfit';">Program Studi</th>
                <th style="padding: 1rem 1.5rem; font-family: 'Outfit';">Nomor SK BAN-PT</th>
                <th style="padding: 1rem 1.5rem; font-family: 'Outfit';">Akreditasi</th>
              </tr>
            </thead>
            <tbody>
              <tr style="border-bottom: 1px solid var(--border);">
                <td style="padding: 1rem 1.5rem; font-weight: 600;">Magister Agronomi</td>
                <td style="padding: 1rem 1.5rem;">8634/SK/BAN-PT/Ak.Ppj/M/XII/2025</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge" style="background-color:#e2e8f0; color:#334155;">B</span></td>
              </tr>
              <tr style="border-bottom: 1px solid var(--border); background-color: var(--bg);">
                <td style="padding: 1rem 1.5rem; font-weight: 600;">Magister Administrasi Publik</td>
                <td style="padding: 1rem 1.5rem;">3694248/AK.03.01/2025</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge badge-primary">A</span></td>
              </tr>
              <tr style="border-bottom: 1px solid var(--border);">
                <td style="padding: 1rem 1.5rem; font-weight: 600;">Magister Hukum</td>
                <td style="padding: 1rem 1.5rem;">8428/SK/BAN-PT/Ak.KP/M/XII/2025</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge badge-secondary">Baik Sekali</span></td>
              </tr>
              <tr style="border-bottom: 1px solid var(--border); background-color: var(--bg);">
                <td style="padding: 1rem 1.5rem; font-weight: 600;">Magister Pendidikan Bahasa Indonesia</td>
                <td style="padding: 1rem 1.5rem;">2499/SK/LAMDIK/Ak/M/XII/2025</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge badge-primary">Unggul</span></td>
              </tr>
              <tr style="border-bottom: 1px solid var(--border);">
                <td style="padding: 1rem 1.5rem; font-weight: 600;">Magister Manajemen</td>
                <td style="padding: 1rem 1.5rem;">1279/DE/A.5/AR.10/VI/2024</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge badge-secondary">Baik Sekali</span></td>
              </tr>
              <tr style="border-bottom: 1px solid var(--border); background-color: var(--bg);">
                <td style="padding: 1rem 1.5rem; font-weight: 600;">Magister Pendidikan Matematika</td>
                <td style="padding: 1rem 1.5rem;">421/SK/LAMDIK/Ak-PB/M/IV/2024</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge badge-secondary">Baik Sekali</span></td>
              </tr>
              <tr style="border-bottom: 1px solid var(--border);">
                <td style="padding: 1rem 1.5rem; font-weight: 600;">Magister Akuntansi</td>
                <td style="padding: 1rem 1.5rem;">418/DE/A.5/AR.11/VII/2024</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge" style="background-color:#e2e8f0; color:#334155;">Baik</span></td>
              </tr>
              <tr style="border-bottom: 1px solid var(--border); background-color: var(--bg);">
                <td style="padding: 1rem 1.5rem; font-weight: 600;">Magister Ilmu Komunikasi</td>
                <td style="padding: 1rem 1.5rem;">014/AK.03.02/2026</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge" style="background-color:#e2e8f0; color:#334155;">Baik</span></td>
              </tr>
              <tr style="border-bottom: 1px solid var(--border);">
                <td style="padding: 1rem 1.5rem; font-weight: 600;">Doktor Hukum (S3)</td>
                <td style="padding: 1rem 1.5rem;">1037/SK/BAN-PT/Ak.P/D/III/2024</td>
                <td style="padding: 1rem 1.5rem;"><span class="badge" style="background-color:#e2e8f0; color:#334155;">Baik</span></td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>
"""

with open("akreditasi.html", "w", encoding="utf-8") as f:
    f.write(get_layout("Akreditasi Program Studi", "akreditasi", akreditasi_content))

# ==========================================
# 3. GENERATE program-s1.html
# ==========================================
s1_content = """
    <section class="section">
      <div class="container">
        <div class="section-title">
          <h2>Program Studi Sarjana (S1)</h2>
          <p>Membina mahasiswa menjadi ahli di berbagai bidang dengan kurikulum berbasis industri dan berdaya saing global.</p>
        </div>

        <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 2rem; margin-top: 3rem;" id="faculties-grid">
          <!-- FH -->
          <div class="scholarship-card" style="border-top-color: var(--primary);">
            <h3 style="color: var(--primary); font-size: 1.3rem; margin-bottom: 1rem;"><i class="fa-solid fa-scale-balanced"></i> FAKULTAS HUKUM</h3>
            <ul style="padding-left: 1.25rem; list-style-type: square; line-height: 1.8;">
              <li>Ilmu Hukum (Terakreditasi <strong>Unggul</strong>)</li>
            </ul>
          </div>

          <!-- FEB -->
          <div class="scholarship-card" style="border-top-color: var(--primary);">
            <h3 style="color: var(--primary); font-size: 1.3rem; margin-bottom: 1rem;"><i class="fa-solid fa-chart-line"></i> FAKULTAS EKONOMI DAN BISNIS</h3>
            <ul style="padding-left: 1.25rem; list-style-type: square; line-height: 1.8;">
              <li>Manajemen (Terakreditasi <strong>Baik Sekali</strong>)</li>
              <li>Akuntansi (Terakreditasi <strong>Baik Sekali</strong>)</li>
              <li>Entrepreneurship (Terakreditasi <strong>Baik</strong>)</li>
              <li>Bisnis Digital (Terakreditasi <strong>Baik</strong>)</li>
            </ul>
          </div>

          <!-- FPS -->
          <div class="scholarship-card" style="border-top-color: var(--primary);">
            <h3 style="color: var(--primary); font-size: 1.3rem; margin-bottom: 1rem;"><i class="fa-solid fa-flask"></i> FAKULTAS PENDIDIKAN DAN SAINS</h3>
            <ul style="padding-left: 1.25rem; list-style-type: square; line-height: 1.8;">
              <li>Pendidikan Bahasa & Sastra Indonesia (Terakreditasi <strong>Unggul</strong>)</li>
              <li>Pendidikan Bahasa Inggris (Terakreditasi <strong>Unggul</strong>)</li>
              <li>Pendidikan Ekonomi (Terakreditasi <strong>Unggul</strong>)</li>
              <li>Pendidikan Matematika (Terakreditasi <strong>Unggul</strong>)</li>
              <li>Pendidikan Guru Sekolah Dasar (Terakreditasi <strong>Unggul</strong>)</li>
              <li>Pendidikan Profesi Guru (PPG) (Terakreditasi <strong>B</strong>)</li>
            </ul>
          </div>

          <!-- FISIP -->
          <div class="scholarship-card" style="border-top-color: var(--primary);">
            <h3 style="color: var(--primary); font-size: 1.3rem; margin-bottom: 1rem;"><i class="fa-solid fa-users"></i> FAKULTAS ILMU SOSIAL DAN ILMU POLITIK</h3>
            <ul style="padding-left: 1.25rem; list-style-type: square; line-height: 1.8;">
              <li>Administrasi Publik (Terakreditasi <strong>Unggul</strong>)</li>
              <li>Ilmu Komunikasi (Terakreditasi <strong>Baik Sekali</strong>)</li>
              <li>Desain Komunikasi Visual (DKV) (Terakreditasi <strong>Baik</strong>)</li>
            </ul>
          </div>

          <!-- FP -->
          <div class="scholarship-card" style="border-top-color: var(--primary);">
            <h3 style="color: var(--primary); font-size: 1.3rem; margin-bottom: 1rem;"><i class="fa-solid fa-seedling"></i> FAKULTAS PERTANIAN</h3>
            <ul style="padding-left: 1.25rem; list-style-type: square; line-height: 1.8;">
              <li>Agroteknologi (Terakreditasi <strong>Baik Sekali</strong>)</li>
              <li>Agribisnis (Terakreditasi <strong>Unggul</strong>)</li>
            </ul>
          </div>

          <!-- FT -->
          <div class="scholarship-card" style="border-top-color: var(--primary);">
            <h3 style="color: var(--primary); font-size: 1.3rem; margin-bottom: 1rem;"><i class="fa-solid fa-gears"></i> FAKULTAS TEKNIK</h3>
            <ul style="padding-left: 1.25rem; list-style-type: square; line-height: 1.8;">
              <li>Teknik Sipil (Terakreditasi <strong>Baik Sekali</strong>)</li>
              <li>Teknik Elektro (Terakreditasi <strong>Baik</strong>)</li>
              <li>Perencanaan Wilayah & Kota (PWK) (Terakreditasi <strong>Baik</strong>)</li>
              <li>Informatika (Terakreditasi <strong>Baik</strong>)</li>
            </ul>
          </div>

          <!-- FK -->
          <div class="scholarship-card" style="border-top-color: var(--primary);">
            <h3 style="color: var(--primary); font-size: 1.3rem; margin-bottom: 1rem;"><i class="fa-solid fa-stethoscope"></i> FAKULTAS KEDOKTERAN</h3>
            <ul style="padding-left: 1.25rem; list-style-type: square; line-height: 1.8;">
              <li>Pendidikan Kedokteran (Terakreditasi <strong>Unggul</strong>)</li>
              <li>Profesi Dokter (Terakreditasi <strong>Unggul</strong>)</li>
            </ul>
          </div>
        </div>
      </div>
    </section>
"""

with open("program-s1.html", "w", encoding="utf-8") as f:
    f.write(get_layout("Program Studi S1", "program-s1", s1_content))

# ==========================================
# 4. GENERATE program-s2.html
# ==========================================
s2_content = """
    <section class="section">
      <div class="container">
        <div class="section-title">
          <h2>Sekolah Pascasarjana (S2 & S3)</h2>
          <p>Membina akademisi, profesional, dan peneliti unggul melalui jenjang Magister dan Doktoral.</p>
        </div>

        <div style="max-width: 800px; margin: 3rem auto 0; display: flex; flex-direction: column; gap: 1.5rem;">
          <div class="scholarship-card" style="border-top-color: var(--secondary);">
            <h3 style="font-size: 1.25rem; margin-bottom: 0.75rem;"><i class="fa-solid fa-graduation-cap"></i> Program Magister (S2)</h3>
            <ul style="padding-left: 1.5rem; list-style-type: disc; line-height: 1.8;">
              <li>Magister Administrasi Publik (Terakreditasi <strong>A</strong>)</li>
              <li>Magister Pendidikan Bahasa Indonesia (Terakreditasi <strong>Unggul</strong>)</li>
              <li>Magister Hukum (Terakreditasi <strong>Baik Sekali</strong>)</li>
              <li>Magister Manajemen (Terakreditasi <strong>Baik Sekali</strong>)</li>
              <li>Magister Pendidikan Matematika (Terakreditasi <strong>Baik Sekali</strong>)</li>
              <li>Magister Agronomi (Terakreditasi <strong>B</strong>)</li>
              <li>Magister Akuntansi (Terakreditasi <strong>Baik</strong>)</li>
              <li>Magister Ilmu Komunikasi (Terakreditasi <strong>Baik</strong>)</li>
            </ul>
          </div>

          <div class="scholarship-card" style="border-top-color: var(--secondary);">
            <h3 style="font-size: 1.25rem; margin-bottom: 0.75rem;"><i class="fa-solid fa-award"></i> Program Doktoral (S3)</h3>
            <ul style="padding-left: 1.5rem; list-style-type: disc; line-height: 1.8;">
              <li>Doktor Ilmu Hukum (Terakreditasi <strong>Baik</strong>)</li>
            </ul>
          </div>
        </div>
      </div>
    </section>
"""

with open("program-s2.html", "w", encoding="utf-8") as f:
    f.write(get_layout("Sekolah Pascasarjana", "program-s2", s2_content))

# ==========================================
# 5. GENERATE fasilitas.html
# ==========================================
fasilitas_content = """
    <section class="section">
      <div class="container">
        <div class="section-title">
          <h2>Fasilitas & Layanan Kampus</h2>
          <p>UGJ memiliki 4 kampus strategis yang didukung oleh ruang kelas ber-AC, perpustakaan digital, laboratorium medis, dan sarana ibadah modern.</p>
        </div>

        <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 2rem; margin-top: 3rem;">
          <!-- Kampus I -->
          <div class="scholarship-card">
            <h3 style="color: var(--primary); font-size: 1.3rem; margin-bottom: 0.5rem;">Kampus I (Pusat)</h3>
            <p style="font-size: 0.9rem; color: var(--text-muted); margin-bottom: 1rem;"><i class="fa-solid fa-map-marker-alt"></i> Jalan Pemuda No. 32, Cirebon</p>
            <p style="margin-bottom: 1.5rem;">Merupakan pusat administrasi Rektorat UGJ, Fakultas Hukum, Fakultas Ekonomi dan Bisnis, Fakultas Ilmu Sosial dan Ilmu Politik, serta ruang pelayanan pendaftaran mahasiswa baru (Lantai 1).</p>
            <a href="https://www.google.com/maps/place/Universitas+Swadaya+Gunung+Jati+(UGJ)" target="_blank" class="btn btn-secondary btn-sm"><i class="fa-solid fa-map-location-dot"></i> Peta Lokasi</a>
          </div>

          <!-- Kampus II -->
          <div class="scholarship-card">
            <h3 style="color: var(--primary); font-size: 1.3rem; margin-bottom: 0.5rem;">Kampus II</h3>
            <p style="font-size: 0.9rem; color: var(--text-muted); margin-bottom: 1rem;"><i class="fa-solid fa-map-marker-alt"></i> Jalan Perjuangan No. 1, Cirebon</p>
            <p style="margin-bottom: 1.5rem;">Kampus bagi Fakultas Pendidikan dan Sains (FPS) serta Fakultas Pertanian. Dilengkapi laboratorium micro-teaching modern, laboratorium bahasa, dan laboratorium tanah/sains.</p>
            <a href="https://maps.app.goo.gl/Tc9mUY11dqJrRgTD8" target="_blank" class="btn btn-secondary btn-sm"><i class="fa-solid fa-map-location-dot"></i> Peta Lokasi</a>
          </div>

          <!-- Kampus III -->
          <div class="scholarship-card">
            <h3 style="color: var(--primary); font-size: 1.3rem; margin-bottom: 0.5rem;">Kampus III</h3>
            <p style="font-size: 0.9rem; color: var(--text-muted); margin-bottom: 1rem;"><i class="fa-solid fa-map-marker-alt"></i> Jalan Perjuangan No. 10, Cirebon</p>
            <p style="margin-bottom: 1.5rem;">Menampung Fakultas Teknik dan Sekolah Pascasarjana UGJ. Memiliki laboratorium sipil/komputer canggih dan ruang seminar modern untuk program Magister/Doktor.</p>
            <a href="https://maps.app.goo.gl/kkEi7BNpS7Xpcx8z7" target="_blank" class="btn btn-secondary btn-sm"><i class="fa-solid fa-map-location-dot"></i> Peta Lokasi</a>
          </div>

          <!-- Kampus IV -->
          <div class="scholarship-card">
            <h3 style="color: var(--primary); font-size: 1.3rem; margin-bottom: 0.5rem;">Kampus IV</h3>
            <p style="font-size: 0.9rem; color: var(--text-muted); margin-bottom: 1rem;"><i class="fa-solid fa-map-marker-alt"></i> Jalan Terusan Pemuda No. 1A, Cirebon</p>
            <p style="margin-bottom: 1.5rem;">Khusus untuk Fakultas Kedokteran. Dilengkapi dengan Laboratorium Anatomi, Histologi, Keterampilan Klinis (OSCE), dan kerja sama rumah sakit jejaring di Cirebon.</p>
            <a href="https://maps.app.goo.gl/NNXtgsGQzN5T3x9Z8" target="_blank" class="btn btn-secondary btn-sm"><i class="fa-solid fa-map-location-dot"></i> Peta Lokasi</a>
          </div>
        </div>
      </div>
    </section>
"""

with open("fasilitas.html", "w", encoding="utf-8") as f:
    f.write(get_layout("Layanan & Fasilitas Kampus", "fasilitas", fasilitas_content))

# ==========================================
# 6. GENERATE beasiswa.html
# ==========================================
beasiswa_content = """
    <section class="section">
      <div class="container">
        <div class="section-title">
          <h2>Program Beasiswa UGJ</h2>
          <p>Daftar opsi bantuan pendidikan yang bisa Anda manfaatkan selama berkuliah di UGJ Cirebon.</p>
        </div>

        <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 2.5rem; margin-top: 3rem;">
          <div class="scholarship-card" style="border-top: 4px solid var(--primary);">
            <h3 style="font-size: 1.3rem; color: var(--primary); margin-bottom: 1rem;">Beasiswa KIP Kuliah</h3>
            <p>Program beasiswa penuh dari Kementerian Pendidikan Tinggi untuk lulusan SLTA yang berprestasi akademik namun memiliki keterbatasan ekonomi. Memberikan gratis biaya kuliah serta uang saku bulanan.</p>
          </div>

          <div class="scholarship-card" style="border-top: 4px solid var(--primary);">
            <h3 style="font-size: 1.3rem; color: var(--primary); margin-bottom: 1rem;">Beasiswa Talenta Indonesia</h3>
            <p>Beasiswa yang ditujukan kepada siswa-siswi yang memiliki bakat kepemimpinan, prestasi kepanduan (pramuka/paskibra), atau juara perlombaan minat/bakat tingkat nasional.</p>
          </div>

          <div class="scholarship-card" style="border-top: 4px solid var(--primary);">
            <h3 style="font-size: 1.3rem; color: var(--primary); margin-bottom: 1rem;">Beasiswa Tahfidz YPSGJ</h3>
            <p>Sebagai wujud apresiasi bagi penghafal Al-Quran. Syarat minimal memiliki hafalan 5 Juz (dibuktikan dengan sertifikat dan tes lisan). Bebas biaya kuliah SPP sesuai kategori.</p>
          </div>

          <div class="scholarship-card" style="border-top: 4px solid var(--primary);">
            <h3 style="font-size: 1.3rem; color: var(--primary); margin-bottom: 1rem;">Beasiswa Prestasi YPSGJ</h3>
            <p>Diberikan kepada lulusan SLTA yang menduduki peringkat paralel di sekolah, atau pemenang kejuaraan olahraga/seni formal tingkat Kabupaten, Provinsi, atau Nasional.</p>
          </div>

          <div class="scholarship-card" style="border-top: 4px solid var(--primary);">
            <h3 style="font-size: 1.3rem; color: var(--primary); margin-bottom: 1rem;">Beasiswa Unggulan</h3>
            <p>Bantuan dana pendidikan kemitraan dari kementerian untuk mahasiswa berprestasi unggul guna menunjang studi sarjana di UGJ.</p>
          </div>

          <div class="scholarship-card" style="border-top: 4px solid var(--primary);">
            <h3 style="font-size: 1.3rem; color: var(--primary); margin-bottom: 1rem;">Beasiswa Mahasiswa Asing</h3>
            <p>Opsi potongan pembiayaan perkuliahan penuh atau parsial khusus bagi pendaftar internasional dari berbagai negara mitra UGJ.</p>
          </div>
        </div>
      </div>
    </section>
"""

with open("beasiswa.html", "w", encoding="utf-8") as f:
    f.write(get_layout("Program Beasiswa", "beasiswa", beasiswa_content))

# ==========================================
# 7. GENERATE informasi-umum.html
# ==========================================
info_content = """
    <section class="section">
      <div class="container">
        <div class="section-title">
          <h2>Informasi Umum Penerimaan</h2>
          <p>Segala hal yang perlu Anda ketahui mengenai persyaratan, jadwal pendaftaran, serta pembiayaan.</p>
        </div>

        <div style="max-width: 800px; margin: 3rem auto 0; background: var(--white); padding: 2.5rem; border-radius: var(--radius-lg); box-shadow: var(--shadow-md);">
          <h3 style="font-size: 1.4rem; color: var(--primary); margin-bottom: 1rem; border-left: 4px solid var(--primary); padding-left: 0.75rem;">Jadwal Gelombang Pendaftaran</h3>
          <p style="margin-bottom: 2rem;">Pendaftaran PMB UGJ dibuka mulai Bulan Januari s.d Agustus 2026 yang terbagi dalam 3 Gelombang Utama:</p>
          <ul style="padding-left: 1.5rem; list-style-type: decimal; line-height: 1.8; margin-bottom: 2rem;">
            <li><strong>Gelombang 1</strong>: Januari - April</li>
            <li><strong>Gelombang 2</strong>: Mei - Juni</li>
            <li><strong>Gelombang 3</strong>: Juli - Agustus</li>
          </ul>

          <h3 style="font-size: 1.4rem; color: var(--primary); margin-bottom: 1rem; border-left: 4px solid var(--primary); padding-left: 0.75rem;">Biaya Pendaftaran</h3>
          <p style="margin-bottom: 2rem;">Biaya pendaftaran untuk mengikuti seleksi reguler UGJ sebesar **Rp 250.000**. Khusus untuk pendaftar melalui jalur <strong>PMDK Rapor</strong>, biaya pendaftaran **GRATIS**.</p>

          <h3 style="font-size: 1.4rem; color: var(--primary); margin-bottom: 1rem; border-left: 4px solid var(--primary); padding-left: 0.75rem;">Persyaratan Berkas</h3>
          <p style="margin-bottom: 1rem;">Calon pendaftar wajib menyiapkan file scan berkas asli berikut dalam format PDF/JPG:</p>
          <ul style="padding-left: 1.5rem; list-style-type: square; line-height: 1.8;">
            <li>Kartu Keluarga (KK)</li>
            <li>KTP (atau Kartu Identitas Anak / KIA)</li>
            <li>Ijazah SLTA (atau SKL bagi lulusan 2026)</li>
            <li>Scan Rapor Semester 1 s.d 5 (Khusus jalur PMDK)</li>
            <li>Sertifikat Nilai UTBK (Khusus jalur UTBK)</li>
            <li>Pas Foto Terbaru (Latar Merah/Biru)</li>
          </ul>
        </div>
      </div>
    </section>
"""

with open("informasi-umum.html", "w", encoding="utf-8") as f:
    f.write(get_layout("Informasi Umum PMB UGJ", "info-umum", info_content))

# ==========================================
# 8. GENERATE alur-pendaftaran.html
# ==========================================
alur_content = """
    <section class="section">
      <div class="container" style="text-align: center;">
        <div class="section-title">
          <h2>Alur Pendaftaran PMB UGJ</h2>
          <p>Berikut adalah infografik alur tahapan registrasi online bagi calon mahasiswa baru Universitas Swadaya Gunung Jati Cirebon.</p>
        </div>

        <div style="max-width: 900px; margin: 3rem auto; background: var(--white); padding: 1.5rem; border-radius: var(--radius-lg); box-shadow: var(--shadow-md); border: 1px solid var(--border);">
          <img src="assets/alur-pendaftaran.png" alt="Infografik Alur Pendaftaran PMB UGJ" style="width: 100%; height: auto; border-radius: var(--radius-sm);" onerror="this.src='https://pmb.ugj.ac.id/wp-content/uploads/2025/04/ALUR-PENDAFTARAN-PMB-UGJ.png'">
        </div>

        <a href="https://register.ugj.ac.id/" target="_blank" class="btn btn-primary btn-lg"><i class="fa-solid fa-arrow-right-to-bracket"></i> Buka Portal Pendaftaran</a>
      </div>
    </section>
"""

with open("alur-pendaftaran.html", "w", encoding="utf-8") as f:
    f.write(get_layout("Alur Pendaftaran", "alur-pendaftaran", alur_content))

# ==========================================
# 9. GENERATE waspada-penipuan.html
# ==========================================
waspada_content = """
    <section class="section">
      <div class="container">
        <div class="section-title">
          <h2>Waspada Penipuan PMB</h2>
          <p style="color: #dc2626; font-weight: 600;">Himbauan penting bagi seluruh calon mahasiswa baru UGJ agar terhindar dari tindak penipuan.</p>
        </div>

        <div style="max-width: 800px; margin: 3rem auto; background: #fff5f5; border: 2px solid #fecaca; padding: 2.5rem; border-radius: var(--radius-lg); box-shadow: var(--shadow-md);">
          <h3 style="color: #991b1b; font-size: 1.4rem; margin-bottom: 1rem;"><i class="fa-solid fa-triangle-exclamation"></i> PERINGATAN !!!</h3>
          <p style="margin-bottom: 1.5rem; line-height: 1.8; color: #7f1d1d;">
            Kami menghimbau kepada para calon mahasiswa baru untuk berhati-hati apabila dihubungi oleh pihak-pihak tidak bertanggung jawab yang meminta sejumlah nominal uang atau melakukan pembayaran biaya pendaftaran/kuliah secara transfer rekening atas nama perorangan/pribadi.
          </p>
          <p style="margin-bottom: 1.5rem; line-height: 1.8; color: #7f1d1d;">
            <strong>Pihak UGJ TIDAK PERNAH</strong> menggunakan rekening pribadi/perorangan untuk transaksi pembayaran pembiayaan kuliah apa pun yang berkaitan dengan pendaftaran mahasiswa baru.
          </p>
          <div style="background: var(--white); padding: 1.5rem; border-radius: var(--radius-sm); border-left: 5px solid #dc2626; margin-bottom: 1.5rem;">
            <p style="font-weight: 700; margin-bottom: 0.5rem; color: var(--dark);">Pembayaran Resmi UGJ Hanya Melalui:</p>
            <ul style="padding-left: 1.25rem; list-style-type: check; line-height: 1.7; color: var(--text);">
              <li>Bank BJB (Virtual Account resmi tagihan pendaftar)</li>
              <li>Merchant Tokopedia Resmi UGJ</li>
              <li>Merchant Shopee Resmi UGJ</li>
            </ul>
          </div>
          <p style="color: #991b1b; font-weight: 600;">Hubungi layanan Call Center Resmi UGJ untuk melakukan konfirmasi apabila Anda menemukan indikasi penipuan.</p>
        </div>
      </div>
    </section>
"""

with open("waspada-penipuan.html", "w", encoding="utf-8") as f:
    f.write(get_layout("Waspada Penipuan", "waspada-penipuan", waspada_content))

# ==========================================
# 10. GENERATE faq.html
# ==========================================
faq_content = """
    <section class="section">
      <div class="container">
        <div class="section-title">
          <h2>Pertanyaan yang Sering Ditanyakan (FAQ)</h2>
          <p>Temukan jawaban instan untuk pertanyaan umum seputar PMB UGJ Cirebon.</p>
        </div>

        <div class="faq-wrapper" style="margin-top: 3rem;">
          <div v-for="(faq, index) in faqs" :key="index" 
               class="faq-item" 
               :class="{ active: faq.isOpen }"
               @click="toggleFaq(index)">
            <div class="faq-header">
              <span class="faq-question">{{ faq.question }}</span>
              <span class="faq-caret"><i class="fa-solid fa-chevron-down"></i></span>
            </div>
            <div class="faq-answer-wrapper">
              <div class="faq-answer">
                {{ faq.answer }}
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
"""

with open("faq.html", "w", encoding="utf-8") as f:
    f.write(get_layout("FAQ PMB UGJ", "faq", faq_content))

# ==========================================
# 11. GENERATE kontak.html
# ==========================================
kontak_content = """
    <section class="section">
      <div class="container">
        <div class="section-title">
          <h2>Informasi Kontak & Layanan PMB</h2>
          <p>Tim PMB UGJ siap membantu menjawab seluruh pertanyaan dan kendala pendaftaran Anda.</p>
        </div>

        <div style="display: grid; grid-template-columns: 1fr 1.2fr; gap: 3rem; margin-top: 3rem; align-items: start;">
          <!-- Contact Detail Cards -->
          <div class="scholarship-card" style="border-top: 4px solid var(--primary);">
            <h3 style="font-size: 1.3rem; color: var(--primary); margin-bottom: 1.5rem;"><i class="fa-solid fa-building-user"></i> Kantor Pelayanan</h3>
            <p style="margin-bottom: 1.5rem; line-height: 1.8;">
              <strong>Biro Pemasaran dan Promosi UGJ</strong><br>
              Gedung Rektorat Lantai 1 Kampus Utama UGJ<br>
              Jalan Pemuda Nomor 32, Kelurahan Sunyaragi, Kecamatan Kesambi, Kota Cirebon, Jawa Barat 45132.
            </p>
            <p style="margin-bottom: 0.5rem;"><strong>Jam Layanan Kantor:</strong></p>
            <ul style="padding-left: 1.25rem; list-style-type: circle; line-height: 1.6; margin-bottom: 1.5rem;">
              <li>Senin - Jumat: 08.00 - 16.00 WIB</li>
              <li>Sabtu: 08.00 - 13.00 WIB</li>
            </ul>
            <a href="https://www.google.com/maps/place/Universitas+Swadaya+Gunung+Jati+(UGJ)" target="_blank" class="btn btn-secondary" style="width: 100%;"><i class="fa-solid fa-map-marked-alt"></i> Petunjuk Arah Google Maps</a>
          </div>

          <!-- Call Center Panel -->
          <div class="scholarship-card" style="border-top: 4px solid var(--secondary);">
            <h3 style="font-size: 1.3rem; color: var(--dark); margin-bottom: 1.5rem;"><i class="fa-solid fa-headset"></i> Layanan Online (WhatsApp)</h3>
            <p style="margin-bottom: 2rem;">Hubungi Customer Service kami via chat WhatsApp untuk respon cepat:</p>
            
            <div style="display: flex; flex-direction: column; gap: 1rem;">
              <a href="https://wa.me/6287820090101" target="_blank" class="btn btn-gold" style="justify-content: flex-start;">
                <i class="fa-brands fa-whatsapp" style="font-size: 1.5rem;"></i> Call Center I (0878-2009-0101)
              </a>
              <a href="https://wa.me/628112180101" target="_blank" class="btn btn-gold" style="justify-content: flex-start;">
                <i class="fa-brands fa-whatsapp" style="font-size: 1.5rem;"></i> Call Center II (0811-2180-101)
              </a>
            </div>

            <div style="margin-top: 2rem; border-top: 1px solid var(--border); padding-top: 1.5rem; display: flex; gap: 1.5rem; justify-content: center;">
              <a href="https://www.instagram.com/pmb.ugj" target="_blank" style="color: var(--primary); font-size: 1.5rem;"><i class="fa-brands fa-instagram"></i></a>
              <a href="https://www.tiktok.com/@pmb.ugj" target="_blank" style="color: var(--primary); font-size: 1.5rem;"><i class="fa-brands fa-tiktok"></i></a>
            </div>
          </div>
        </div>
      </div>
    </section>
"""

with open("kontak.html", "w", encoding="utf-8") as f:
    f.write(get_layout("Layanan Kontak Penting", "kontak", kontak_content))

# ==========================================
# 12. GENERATE ods.html
# ==========================================
ods_content = """
    <section class="section">
      <div class="container">
        <div class="section-title">
          <h2>Layanan One Day Service (ODS)</h2>
          <p>Proses cepat pendaftaran, seleksi CBT, hingga pengumuman kelulusan dalam waktu 1 hari saja.</p>
        </div>

        <div style="max-width: 800px; margin: 3rem auto; background: var(--white); padding: 2.5rem; border-radius: var(--radius-lg); box-shadow: var(--shadow-md);">
          <h3 style="color: var(--primary); font-size: 1.3rem; margin-bottom: 1rem;"><i class="fa-solid fa-bolt"></i> Apa itu ODS UGJ?</h3>
          <p style="margin-bottom: 2rem; line-height: 1.8;">
            Layanan One Day Service (ODS) merupakan inovasi pelayanan penerimaan mahasiswa baru UGJ yang efisien. Calon mahasiswa cukup datang membawa berkas persyaratan ke Gedung Rektorat UGJ, melakukan input pendaftaran, melaksanakan ujian CBT di lokasi, dan menerima hasil kelulusan di hari yang sama.
          </p>

          <h3 style="color: var(--primary); font-size: 1.3rem; margin-bottom: 1rem;"><i class="fa-solid fa-list-check"></i> Prosedur Layanan ODS:</h3>
          <ul style="padding-left: 1.5rem; list-style-type: decimal; line-height: 1.8; margin-bottom: 2rem;">
            <li>Calon mahasiswa datang ke ruang PMB UGJ (Gedung Rektorat Lantai 1) dengan membawa berkas asli.</li>
            <li>Petugas membantu pengisian formulir pendaftaran digital.</li>
            <li>Pembayaran biaya pendaftaran langsung dikonfirmasi di tempat.</li>
            <li>Melaksanakan ujian seleksi CBT (Computer Based Test) di laboratorium komputer PMB UGJ.</li>
            <li>Pengumuman nilai ujian keluar secara realtime dan surat keputusan kelulusan diterbitkan.</li>
          </ul>

          <a href="https://register.ugj.ac.id/" target="_blank" class="btn btn-primary"><i class="fa-solid fa-user-check"></i> Mulai Pendaftaran Online</a>
        </div>
      </div>
    </section>
"""

with open("ods.html", "w", encoding="utf-8") as f:
    f.write(get_layout("Layanan One Day Service", "ods", ods_content))

print("Static pages built successfully!")
