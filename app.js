const { createApp, ref } = Vue;

createApp({
  setup() {
    // Interactive states
    const isMobileMenuOpen = ref(false);
    const activePathId = ref('pmdk');
    const activeMenuDropdown = ref(null);

    // Navigation structure
    const navigation = {
      brandLogo: 'https://pmb.ugj.ac.id/wp-content/uploads/2024/06/cropped-Desain-tanpa-judul-4-1-scaled-235x78.png',
      brandName: 'PMB UGJ',
      links: [
        { name: 'Beranda', url: '#' },
        {
          name: 'Tentang UGJ',
          url: '#',
          submenu: [
            { name: 'Akreditasi Prodi', url: 'https://pmb.ugj.ac.id/akreditasi-program-studi/' },
            { name: 'Program Sarjana (S1)', url: 'https://pmb.ugj.ac.id/program-studi-s1/' },
            { name: 'Sekolah Pascasarjana (S2)', url: 'https://pmb.ugj.ac.id/program-pascasarjana-s2/' },
            { name: 'Rekognisi Pembelajaran Lampau (RPL)', url: 'https://rpl.ugj.ac.id' },
            { name: 'Program Internasional', url: 'https://international.ugj.ac.id/' },
            { name: 'Fasilitas Kampus', url: 'https://pmb.ugj.ac.id/layanan-dan-fasilitas-kampus/' }
          ]
        },
        {
          name: 'Informasi',
          url: '#',
          submenu: [
            { name: 'Informasi Umum', url: 'https://pmb.ugj.ac.id/informasi-umum-pmb-ugj/' },
            { name: 'Layanan ODS', url: 'https://pmb.ugj.ac.id/layanan-one-day-service-ods/' },
            { name: 'Alur Pendaftaran', url: 'https://pmb.ugj.ac.id/alur-pendaftaran-pmb-ugj/' },
            { name: 'Waspada Penipuan', url: 'https://pmb.ugj.ac.id/waspada-penipuan/' },
            { name: 'FAQ', url: 'https://pmb.ugj.ac.id/faq-pmb-ugj-ta-2024-2025/' }
          ]
        },
        { name: 'Beasiswa', url: 'https://pmb.ugj.ac.id/beasiswa-ugj/' },
        { name: 'Unduh Brosur', url: 'https://pmb.ugj.ac.id/unduh-brosur-dan-katalog/' },
        { name: 'Pengumuman', url: 'https://pmb.ugj.ac.id/category/annoucements/' },
        { name: 'Kontak', url: 'https://pmb.ugj.ac.id/informasi-kontak-penting/' }
      ],
      cta: {
        name: 'Pendaftaran',
        url: 'https://register.ugj.ac.id/'
      }
    };

    // Admission Pathways Data
    const pathways = ref([
      {
        id: 'pmdk',
        title: 'PMDK Rapor',
        icon: '📄',
        shortDesc: 'Jalur seleksi menggunakan rata-rata nilai rapor SLTA.',
        longDesc: 'Jalur PMDK Rapor diperuntukan bagi Lulusan SLTA Fresh Graduate yang memiliki rata-rata nilai rapor minimal 75 dari semester ganjil kelas 10 sampai semester ganjil kelas 12.',
        badge: 'Tanpa Tes Tulis'
      },
      {
        id: 'utbk',
        title: 'Skor UTBK',
        icon: '✍️',
        shortDesc: 'Jalur seleksi menggunakan sertifikat hasil nilai UTBK.',
        longDesc: 'Jalur Skor UTBK diperuntukan bagi Lulusan SLTA Fresh Graduate dan 2 (dua) tahun sebelumnya yang memiliki Sertifikat Hasil UTBK.',
        badge: 'Pakai Skor UTBK'
      },
      {
        id: 'reguler',
        title: 'Reguler',
        icon: '🏫',
        shortDesc: 'Jalur umum melalui ujian CBT (Computer Based Test).',
        longDesc: 'Jalur Reguler terdiri dari jenjang Sarjana, Magister, dan Doktoral. Seleksi jalur reguler dilakukan menggunakan Computer Based Test (CBT) pada sistem pendaftaran PMB UGJ.',
        badge: 'Ujian CBT'
      },
      {
        id: 'rpl',
        title: 'RPL',
        icon: '🔄',
        shortDesc: 'Rekognisi Pembelajaran Lampau untuk pekerja/pengalaman.',
        longDesc: 'Jalur RPL diperuntukkan bagi pendaftar RPL Sarjana (S1) & RPL Magister (S2) yang memenuhi syarat dan ketentuan yang berlaku, mengonversi pengalaman kerja/pendidikan non-formal menjadi SKS.',
        badge: 'Konversi SKS'
      },
      {
        id: 'pindahan',
        title: 'Pindahan',
        icon: '✈️',
        shortDesc: 'Jalur transfer dari Perguruan Tinggi lain.',
        longDesc: 'Jalur Pindahan diperuntukkan bagi mahasiswa yang pindah dari Perguruan Tinggi lain ke UGJ melalui proses administrasi dan konversi nilai mata kuliah yang sudah ditempuh.',
        badge: 'Transfer Kuliah'
      },
      {
        id: 'ods',
        title: 'One Day Service',
        icon: '⚡',
        shortDesc: 'Layanan pendaftaran & seleksi selesai dalam satu hari.',
        longDesc: 'Jalur ODS (One Day Service) merupakan layanan pendaftaran PMB UGJ dengan proses pendaftaran, seleksi, hingga pengumuman yang bisa diselesaikan dalam waktu satu hari.',
        badge: 'Proses Kilat'
      }
    ]);

    // Timeline Steps Data
    const steps = [
      { step: '01', title: 'Registrasi Akun', desc: 'Buka portal register.ugj.ac.id untuk membuat akun pendaftar baru.' },
      { step: '02', title: 'Lengkapi Data', desc: 'Isi biodata diri, data keluarga, data sekolah, serta upload dokumen persyaratan.' },
      { step: '03', title: 'Pilih Jalur & Prodi', desc: 'Pilih program studi impian Anda dan jalur seleksi yang sesuai.' },
      { step: '04', title: 'Pembayaran', desc: 'Lakukan pembayaran biaya pendaftaran via Bank BJB, Shopee, atau Tokopedia.' },
      { step: '05', title: 'Seleksi & Pengumuman', desc: 'Ikuti proses seleksi (atau verifikasi berkas) dan cek kelulusan Anda secara langsung.' }
    ];

    // Scholarships Data
    const scholarships = [
      { title: 'Beasiswa Talenta Indonesia', desc: 'Diberikan kepada calon mahasiswa dengan prestasi minat, bakat, kepemimpinan, atau prestasi khusus tingkat nasional.' },
      { title: 'Beasiswa KIP Kuliah', desc: 'Program beasiswa penuh dari pemerintah (Kementerian Pendidikan Tinggi, Sains, dan Teknologi) untuk calon mahasiswa berprestasi yang memiliki keterbatasan ekonomi.' },
      { title: 'Beasiswa Unggulan', desc: 'Beasiswa bergengsi bagi putra-putri berprestasi tinggi untuk melanjutkan studi di UGJ.' },
      { title: 'Beasiswa Tahfidz YPSGJ', desc: 'Dukungan pendidikan bagi penghafal Al-Quran (minimal 5 Juz) berupa pembebasan biaya kuliah sesuai ketentuan.' },
      { title: 'Beasiswa Prestasi YPSGJ', desc: 'Apresiasi bagi lulusan SLTA berprestasi akademik tinggi atau pemenang kejuaraan olahraga/seni minimal tingkat kabupaten/kota.' },
      { title: 'Beasiswa Mahasiswa Asing', desc: 'Beasiswa khusus bagi mahasiswa internasional yang ingin menempuh pendidikan sarjana atau pascasarjana di UGJ.' }
    ];

    // FAQs Data
    const faqs = ref([
      {
        question: 'Kapan pendaftaran PMB UGJ dibuka?',
        answer: 'Pendaftaran Penerimaan Mahasiswa Baru (PMB) UGJ dibuka setiap tahun akademik dalam beberapa gelombang. Biasanya dimulai dari bulan Januari hingga Agustus. Detail jadwal gelombang terbaru dapat dilihat di portal pendaftaran.',
        isOpen: false
      },
      {
        question: 'Bagaimana cara melakukan pembayaran biaya pendaftaran?',
        answer: 'Pembayaran biaya pendaftaran UGJ sangat mudah dan fleksibel. Anda dapat membayar melalui teller atau ATM Bank BJB, merchant Shopee, atau Tokopedia dengan memasukkan kode bayar pendaftaran Anda.',
        isOpen: false
      },
      {
        question: 'Apakah ada program kuliah kelas karyawan atau sore?',
        answer: 'Ya, UGJ menyelenggarakan kelas reguler B (kelas sore/karyawan) untuk beberapa program studi tertentu. Silakan hubungi Call Center atau kunjungi bagian pendaftaran untuk informasi prodi yang tersedia.',
        isOpen: false
      },
      {
        question: 'Apakah UGJ menyediakan beasiswa bagi calon mahasiswa baru?',
        answer: 'Sangat banyak! UGJ menyediakan berbagai beasiswa seperti KIP Kuliah, Beasiswa Talenta Indonesia, Beasiswa Tahfidz, Beasiswa Prestasi YPSGJ, serta kerja sama beasiswa instansi seperti Bank Indonesia.',
        isOpen: false
      },
      {
        question: 'Di mana lokasi kampus Universitas Swadaya Gunung Jati?',
        answer: 'UGJ memiliki 4 lokasi kampus strategis di Kota Cirebon. Kampus Utama (Kampus I) berada di Jalan Pemuda No. 32 Cirebon. Informasi lengkap dan peta lokasi masing-masing kampus tertera di bagian bawah landing page ini.',
        isOpen: false
      }
    ]);

    // Helper actions
    const toggleMobileMenu = () => {
      isMobileMenuOpen.value = !isMobileMenuOpen.value;
    };

    const toggleDropdown = (index) => {
      if (activeMenuDropdown.value === index) {
        activeMenuDropdown.value = null;
      } else {
        activeMenuDropdown.value = index;
      }
    };

    const selectPath = (id) => {
      activePathId.value = id;
    };

    const toggleFaq = (index) => {
      faqs.value[index].isOpen = !faqs.value[index].isOpen;
    };

    return {
      isMobileMenuOpen,
      activePathId,
      activeMenuDropdown,
      navigation,
      pathways,
      steps,
      scholarships,
      faqs,
      toggleMobileMenu,
      toggleDropdown,
      selectPath,
      toggleFaq
    };
  }
}).mount('#app');
