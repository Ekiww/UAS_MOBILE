import json
import re
import unicodedata

category_config = [
  {
    "nama": "Metabolik & Jantung",
    "color": "#317f83"
  },
  {
    "nama": "Pencernaan & Lambung",
    "color": "#6f7f35"
  },
  {
    "nama": "Pernapasan & Batuk",
    "color": "#4d9355"
  },
  {
    "nama": "Nyeri, Radang & Sendi",
    "color": "#b85d55"
  },
  {
    "nama": "Imun & Antioksidan",
    "color": "#2d8a55"
  },
  {
    "nama": "Kulit, Luka & Rambut",
    "color": "#d99a28"
  },
  {
    "nama": "Kesehatan Wanita & Reproduksi",
    "color": "#8067a9"
  },
  {
    "nama": "Relaksasi & Saraf",
    "color": "#5b7f99"
  },
  {
    "nama": "Umum & Nutrisi",
    "color": "#78857e"
  }
]

classification_rules = {
  "Metabolik & Jantung": [
    "gula darah",
    "diabetes",
    "kolesterol",
    "tekanan darah",
    "hipertensi",
    "jantung",
    "peredaran darah",
    "penyumbatan",
    "sirkulasi",
    "berat badan",
    "diet",
    "obesitas",
    "lemak",
    "stroke"
  ],
  "Pencernaan & Lambung": [
    "pencernaan",
    "lambung",
    "maag",
    "asam lambung",
    "diare",
    "sembelit",
    "kembung",
    "mual",
    "muntah",
    "nafsu makan",
    "cacingan",
    "usus",
    "buang air besar",
    "tukak",
    "bab",
    "gluten"
  ],
  "Pernapasan & Batuk": [
    "batuk",
    "flu",
    "tenggorokan",
    "asma",
    "napas",
    "pernapasan",
    "sinus",
    "pilek",
    "bronkitis",
    "dahak"
  ],
  "Nyeri, Radang & Sendi": [
    "nyeri",
    "radang",
    "peradangan",
    "inflamasi",
    "antiinflamasi",
    "rematik",
    "sendi",
    "otot",
    "sakit kepala",
    "migrain",
    "panas",
    "demam",
    "bengkak",
    "arthritis",
    "pegal"
  ],
  "Imun & Antioksidan": [
    "imun",
    "imunitas",
    "kekebalan",
    "antioksidan",
    "radikal bebas",
    "daya tahan",
    "kanker",
    "vitamin",
    "mineral"
  ],
  "Kulit, Luka & Rambut": [
    "kulit",
    "luka",
    "jerawat",
    "rambut",
    "sariawan",
    "antiseptik",
    "antibakteri",
    "bakteri",
    "jamur",
    "infeksi",
    "gatal",
    "gigitan",
    "bau badan",
    "mulut",
    "gigi"
  ],
  "Kesehatan Wanita & Reproduksi": [
    "asi",
    "haid",
    "hamil",
    "kehamilan",
    "melahirkan",
    "persalinan",
    "pascapersalinan",
    "menstruasi",
    "sperma",
    "kesuburan",
    "reproduksi",
    "janin",
    "ibu hamil",
    "nifas",
    "program hamil"
  ],
  "Relaksasi & Saraf": [
    "stres",
    "stress",
    "cemas",
    "kecemasan",
    "tidur",
    "insomnia",
    "depresi",
    "menenangkan",
    "otak",
    "daya ingat",
    "aromaterapi"
  ]
}

tanaman_data = [
   {
    "no": "1",
    "tanggalTanam": "22 Juni 2026",
    "nama": "Pacing Pentul",
    "namaLatin": "Costus spicatus",
    "bagian": "Rimpang, Batang, Daun",
    "manfaatUtama": "Menurunkan kadar gula darah, sumber antioksidan dan mengatasi peradangan, meredakan nyeri dan infeksi serta pertolongan pertama karena gigitan ular, merawat rambut",
    "caraPengolahan": "Rebus 15-20 g rimpang/batang bersih dengan 3 gelas air hingga tersisa 1 gelas, saring dan minum 2x sehari. Untuk rambut, tumbuk daun segar berlendir dan balurkan ke kulit kepala.",
    "caraMenanam": "Tanam stek batang atau anakan rimpang di tanah gembur berhumus. Siram 1x sehari dan letakkan di tempat teduh hingga semi-terbuka."
  },
  {
    "no": "2",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Kunyit",
    "namaLatin": "Curcuma longa",
    "bagian": "Rimpang",
    "manfaatUtama": "Menjaga sistem kekebalan tubuh, melindungi tubuh dari radikal bebas, menurunkan risiko penyakit jantung, meredakan gejala depresi & mencegah kanker.",
    "caraPengolahan": "Parut 2 ruas kunyit segar, seduh dengan 200 ml air hangat, tambahkan 1 sdt madu dan perasan jeruk nipis. Minum pagi hari.",
    "caraMenanam": "Tanam rimpang tua bertunas di tanah lempung berpasir gembur dengan sinar matahari penuh. Siram 1-2 hari sekali dan panen pada umur 8-10 bulan."
  },
  {
    "no": "3",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Jahe Hitam / Kencur Hitam",
    "namaLatin": "Kaempferia parviflora",
    "bagian": "Rimpang (batang menjalar di bawah tanah)",
    "manfaatUtama": "Meningkatkan vitalitas fisik, meningkatkan kebugaran, meredakan peradangan & nyeri otot, menguatkan kekebalan tubuh, kaya antioksidan menyehatkan jantung",
    "caraPengolahan": "Iris tipis 1 ruas jahe hitam, rebus dalam 250 ml air selama 10 menit. Saring dan minum selagi hangat untuk memulihkan stamina.",
    "caraMenanam": "Tanam rimpang bertunas di media porous (tanah, sekam, pupuk organik). Jaga kelembapan tanah dan tempatkan di area naungan semi-teduh."
  },
  {
    "no": "4",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Ganyong",
    "namaLatin": "Canna edullis Ker Gawl",
    "bagian": "Umbi dan patinya",
    "manfaatUtama": "Mengatasi masalah lambung seperti meredakan gejala maag, asam lambung & iritasi usus, mendukung kesehatan pencernaan & mengatasi diare, ramah untuk diet karena mudah dicerna dan bebas gluten, mencegah anemia dan aman untuk ibu hamil",
    "caraPengolahan": "Larutkan 2 sdm tepung pati ganyong dengan air hangat hingga mengental menjadi bubur bening halus, konsumsi selagi hangat sebelum makan.",
    "caraMenanam": "Tanam anakan tunas umbi di tanah gembur yang dalam dan subur. Pastikan terpapar sinar matahari penuh dan siram secara teratur."
  },
  {
    "no": "5",
    "tanggalTanam": "4 Juni 2026",
    "nama": "Bangle",
    "namaLatin": "Zingiber montanum",
    "bagian": "Daun, Rimpang",
    "manfaatUtama": "Meredakan nyeri sendi, nyeri otot & rematik, mengatasi masalah pencernaan (kembung, sembelit, mual), melegakan pernapasan saat flu, mengatasi nyeri haid & menurunkan panas",
    "caraPengolahan": "Parut rimpang bangle lalu balurkan ke area sendi yang nyeri, atau rebus 1 ruas memar dengan 1 gelas air untuk diminum saat demam.",
    "caraMenanam": "Tanam potongan rimpang tua di tanah subur kaya humus. Siram 1x sehari di pagi hari dan berikan sinar matahari langsung."
  },
  {
    "no": "6",
    "tanggalTanam": "10 Juni 2026",
    "nama": "Honje/ Kecombrang",
    "namaLatin": "Etlingera elatior",
    "bagian": "Tunas/ Batang Muda, Bunga & Buah, Batang",
    "manfaatUtama": "Sumber antioksidan tinggi, menangkal radikal bebas & mencegah kerusakan sel, antibakteri & antiseptik, menghilangkan bau badan, melancarkan buang air besar, antiinflamasi & meredakan nyeri & bengkak.",
    "caraPengolahan": "Iris halus bunga dan batang mudanya untuk lalapan, sambal, atau campuran sayur. Rebus daun dan batangnya untuk air bilasan mandi penghilang bau badan.",
    "caraMenanam": "Tanam rimpang anakan berakar pada tanah basah dan lembap kaya humus. Butuh sinar matahari penuh dan penyiraman rutin 1-2 kali sehari."
  },
  {
    "no": "7",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Temu Ireng",
    "namaLatin": "Curcuma aeruginosa Roxb.",
    "bagian": "Rimpang",
    "manfaatUtama": "Menambah nafsu makan, mengatasi cacingan, melancarkan peredaran darah, membantu pemulihan pascapersalinan. Memiliki sifat antioksidan, antibakteri, dan antiinflamasi yang diolah jadi jamu pereda nyeri.",
    "caraPengolahan": "Parut 1 ruas temu ireng, peras airnya, campurkan dengan 1 sdm madu dan sedikit air matang hangat. Minum secara teratur.",
    "caraMenanam": "Tanam rimpang tua bertunas di tanah gembur kaya bahan organik. Siram rutin dan tempatkan di area dengan sinar matahari penuh."
  },
  {
    "no": "8",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Temulawak",
    "namaLatin": "Curcuma xanthorrhiza Roxb",
    "bagian": "Rimpang (akar batang yang membesar)",
    "manfaatUtama": "Antioksidan Alami yang dapat membantu melawan radikal bebas dalam tubuh yang dapat menyebabkan kerusakan sel & berbagai penyakit kronis. Antiradang, pelindung hati (Hepatoprotektor) & meningkatkan sistem kekebalan tubuh.",
    "caraPengolahan": "Kupas dan iris 25 g temulawak segar, rebus dengan 500 ml air bersama sedikit gula aren hingga tersisa 300 ml. Minum hangat 2x sehari.",
    "caraMenanam": "Tanam rimpang bertunas dengan kedalaman 5-7 cm pada tanah gembur berpasir. Pastikan drainase baik agar rimpang tidak membusuk."
  },
  {
    "no": "9",
    "tanggalTanam": "14 Juni 2026",
    "nama": "Temu Mangga",
    "namaLatin": "Curcuma mangga",
    "bagian": "Rimpang",
    "manfaatUtama": "Melancarkan pencernaan, pereda nyeri haid, penambah nafsu makan, memiliki sifat antioksidan & antibakteri meredakan jerawat",
    "caraPengolahan": "Kupas rimpang muda yang beraroma mangga, cuci dengan air garam, konsumsi langsung sebagai lalapan segar atau diseduh air panas.",
    "caraMenanam": "Tanam rimpang berakar pada tanah lempung berpasir. Siram secukupnya dan letakkan di tempat dengan sinar matahari 70-100%."
  },
  {
    "no": "10",
    "tanggalTanam": "6 Juni 2026",
    "nama": "Ginseng Jawa / Kolesom Jawa",
    "namaLatin": "Talinum paniculatum",
    "bagian": "Daun, Akar",
    "manfaatUtama": "Kaya senyawa saponin & flavonoid, digunakan untuk meningkatkan stamina, melancarkan ASI, meredakan radang mempercepat penyembuhan luka, dan menjaga vitalitas.",
    "caraPengolahan": "Tumis daun muda sebagai sayuran sehat penambah ASI, atau rebus akar keringnya dengan air sebagai tonik penambah stamina tubuh.",
    "caraMenanam": "Tancapkan stek batang ke tanah subur atau semai dari biji hitamnya. Siram 1x sehari, sangat mudah tumbuh di tempat terang."
  },
  {
    "no": "11",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Temu Kunci",
    "namaLatin": "Boesenbergia rotunda",
    "bagian": "Rimpangnya (akar tinggal)",
    "manfaatUtama": "Menjaga kesehatan sistem pencernaan, peredam batuk kering, meningkatkan daya tahan tubuh, menjaga kesehatan mulut, meningkatkan kualitas sperma, mendukung kesehatan wanita pasca melahirkan",
    "caraPengolahan": "Parut 2 ruas rimpang temu kunci, peras airnya, tambahkan sejumput garam halus, gunakan untuk berkumur atau diminum 1 sdt.",
    "caraMenanam": "Tanam rimpang vertikal bertunas di tanah gembur lembap. Letakkan di bawah naungan semi-teduh dan siram setiap hari."
  },
  {
    "no": "12",
    "tanggalTanam": "14 Juni 2026",
    "nama": "Kunyit Hitam",
    "namaLatin": "Curcuma caesia",
    "bagian": "Rimpang",
    "manfaatUtama": "Membantu mengatasi kecemasan dan insomnia, sebagai aromaterapi, meredakan sakit kepala (migrain) & haid, menenangkan kulit teriritasi akibat gigitan serangga /luka ringan, perawatan tubuh, pengusir serangga",
    "caraPengolahan": "Seduh 1 sdt bubuk/irisan kunyit hitam kering dengan 200 ml air panas mendidih. Minum 1 jam sebelum tidur.",
    "caraMenanam": "Tanam rimpang dengan minimal 2 mata tunas pada tanah gembur kaya humus. Siram teratur dan berikan naungan 20-30%."
  },
  {
    "no": "13",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Jahe Putih",
    "namaLatin": "Zingiber officinale",
    "bagian": "Rimpangnya (batang yang menjalar di bawah tanah)",
    "manfaatUtama": "Meredakan masalah pencernaan untuk mengatasi perut kembung, mual, muntah (termasuk mual saat hamil), & membantu meredakan gejala maag dan radang usus, menghangatkan tubuh dan meredakan batuk, meningkatkan imunitas dan melawan infeksi & mengontrol kadar gula darah.",
    "caraPengolahan": "Memarkan 2 ruas jahe putih, rebus dalam 300 ml air bersama 1 batang serai dan gula merah selama 15 menit. Minum hangat.",
    "caraMenanam": "Tanam rimpang tua di tanah gembur bersekam dengan sinar matahari penuh. Siram secara teratur namun hindari media becek."
  },
  {
    "no": "14",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Jahe Merah",
    "namaLatin": "Zingiber officinale var. rubrum",
    "bagian": "Rimpang",
    "manfaatUtama": "Meredakan batuk dan radang tenggorokan, meredakan nyeri otot dan inflamasi, meningkatkan imunitas, dan mengatasi gangguan pencernaan seperti perut kembung, mual",
    "caraPengolahan": "Iris dan memarkan 2 ruas jahe merah, rebus dengan 300 ml air bersama sedikit kayu manis dan cengkeh. Minum hangat untuk kekebalan tubuh.",
    "caraMenanam": "Tanam rimpang bertunas pada polybag/karung dengan media tanah, sekam bakar, dan kompos. Siram 1x sehari di pagi hari."
  },
  {
    "no": "15",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Kunyit Putih/ Temu Putih",
    "namaLatin": "Curcuma zedoaria",
    "bagian": "Rimpang (akar tinggal)",
    "manfaatUtama": "Menghambat pertumbuhan sel abnormal/ kanker di dalam tubuh, meredakan nyeri & pembengkakan, mencegah diare, penurun panas & pereda sakit tradisional.",
    "caraPengolahan": "Iris tipis 10 g rimpang segar, rebus dengan 400 ml air hingga tersisa 200 ml. Minum selagi hangat 1-2 kali sehari.",
    "caraMenanam": "Tanam rimpang bertunas di tanah lempung gembur berpasir. Siram secukupnya dan letakkan di tempat yang terkena sinar matahari."
  },
  {
    "no": "16",
    "tanggalTanam": "10 Juni 2026",
    "nama": "Lempuyang",
    "namaLatin": "Zingiber zerumbet",
    "bagian": "Rimpang/ Umbi (akar), Bunga",
    "manfaatUtama": "Rimpang (Umbi akar): Umumnya diolah jadi jamu atau direbus airnya. Rimpang ini kaya minyak esensial dan senyawa antiinflamasi yang berkhasiat untuk: meredakan radang, nyeri sendi / rematik, meredakan asam lambung & perut kembung",
    "caraPengolahan": "Parut rimpang lempuyang lalu peras airnya, campurkan dengan madu dan air hangat untuk meredakan lambung serta menambah nafsu makan.",
    "caraMenanam": "Tanam rimpang pada tanah gembur subur. Toleran terhadap area semi-teduh dan siram secara rutin 1x sehari."
  },
  {
    "no": "17",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Kapulaga",
    "namaLatin": "Amomum compactum",
    "bagian": "Biji",
    "manfaatUtama": "Kaya antioksidan dan minyak atsiri, untuk mengontrol tekanan darah dan gula darah, mengatasi masalah pencernaan (kembung/ mual), melawan infeksi bakteri, menyegarkan napas, meredakan batuk & asma serta mengurangi nyeri haid.",
    "caraPengolahan": "Memarkan 3-5 butir biji kapulaga, seduh bersama teh hangat atau rebus bersama jahe dan madu untuk melegakan pernapasan.",
    "caraMenanam": "Tanam anakan rumpun di bawah naungan pohon peneduh (teduh 50%). Jaga tanah selalu lembap kaya serasah daun."
  },
  {
    "no": "18",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Lidah Buaya (Lokal) / Bercorak",
    "namaLatin": "Aloe barbadensis / Aloe vera var. chinensis",
    "bagian": "Gel bening di dalam pelepah daunnya",
    "manfaatUtama": "Melembapkan & Menghaluskan Kulit, menyembuhkan luka ringan, mengurangi peradangan, membantu mengatasi jerawat",
    "caraPengolahan": "Kupas kulit hijau, bilas lendir kuningnya hingga bersih, oleskan gel bening langsung ke kulit/kulit kepala atau rebus gel untuk minuman dingin.",
    "caraMenanam": "Tanam anakan tunas di media berpasir dan berpori. Letakkan di tempat terang dan siram cukup 2-3 hari sekali."
  },
  {
    "no": "19",
    "tanggalTanam": "2 Juni 2026",
    "nama": "Serai",
    "namaLatin": "Cymbopogon citratus",
    "bagian": "Batang, daun",
    "manfaatUtama": "Mencegah gigi berlubang, meredakan diare, mengatasi tukak lambung, meredakan sakit kepala & migrain, mengatasi infeksi jamur, menurunkan tekanan darah & kolesterol, mencegah penyumbatan jantung, mengatasi rheumatoid arthritis, mengatasi kecemasan, menurunkan risiko kanker",
    "caraPengolahan": "Memarkan 2 batang serai bagian putihnya, rebus dalam 300 ml air selama 10-15 menit. Minum hangat bersama madu atau perasan jeruk lemon.",
    "caraMenanam": "Tanam rumpun batang berakar langsung di tanah kebun terbuka. Siram 1x sehari dan pastikan mendapat sinar matahari penuh 100%."
  },
  {
    "no": "20",
    "tanggalTanam": "20 Juni 2026",
    "nama": "Talas Pari/ Buntil",
    "namaLatin": "Colocasia esculenta",
    "bagian": "Umbi, Daun, Batang / pelepah",
    "manfaatUtama": "Mencegah sembelit dan menyehatkan usus, menjaga gula darah dan berat badan, sumber energi, menjaga kesehatan jantung & tekanan darah.",
    "caraPengolahan": "Rebus atau kukus umbi hingga benar-benar matang agar getah gatal hilang. Daun muda dilayukan dan diolah menjadi sayur buntil.",
    "caraMenanam": "Tanam anakan tunas umbi di tanah basah berlumpur atau gembur kaya air. Butuh sinar matahari penuh dan penyiraman teratur."
  },
  {
    "no": "21",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Talas",
    "namaLatin": "Colocasia esculenta L",
    "bagian": "Umbi, Daun",
    "manfaatUtama": "Mencegah sembelit, mengontrol gula darah & menjaga tekanan darah stabil, alternatif diet untuk penurun berat badan, meningkatkan kekebalan tubuh, menjaga kesehatan mata & tubuh",
    "caraPengolahan": "Kupas dan rendam umbi dalam air garam sebelum dikukus atau dipanggang hingga empuk sebagai pengganti karbohidrat sehat.",
    "caraMenanam": "Tanam umbi berakar di bedengan gembur. Berikan pupuk kandang dan pastikan kelembapan tanah terjaga dengan baik."
  },
  {
    "no": "203",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Ubi Jalar Kuning",
    "namaLatin": "Ipomoea batatas",
    "bagian": "Akar/ Umbi",
    "manfaatUtama": "Umbi ini kaya akan beta-karoten, vitamin A, dan serat yang sangat baik untuk kesehatan mata, mendukung sistem kekebalan tubuh, melancarkan pencernaan, serta membantu menstabilkan gula darah",
    "caraPengolahan": "Cuci bersih umbi lalu kukus selama 30 menit. Pucuk daun mudanya dapat ditumis sebagai sayuran kaya zat besi.",
    "caraMenanam": "Tancapkan stek batang sulur sepanjang 20 cm di atas guludan tanah gembur berpasir. Siram teratur di tempat terbuka bersinar matahari penuh."
  },
  {
    "no": "22",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Bunga Telang",
    "namaLatin": "Clitoria ternatea",
    "bagian": "Mahkota bunga / kelopak bunga",
    "manfaatUtama": "Antioksidan alami yang membantu mengurangi risiko kerusakan sel, mendukung kesehatan mata, antiinflamasi/ mengurangi peradangan, membantu menenangkan pikiran dan meningkatkan kualitas tidur, pewarna makanan alami",
    "caraPengolahan": "Seduh 5-7 kuntum bunga telang segar/kering dengan 200 ml air mendidih. Tambahkan perasan lemon dan madu sesuai selera.",
    "caraMenanam": "Rendam biji dalam air hangat semalam lalu semai di tanah gembur. Berikan tiang atau kawat rambatan dan sinar matahari penuh."
  },
  {
    "no": "23",
    "tanggalTanam": "20 Juni 2026",
    "nama": "Merica Merah",
    "namaLatin": "Piper nigrum L",
    "bagian": "Buah",
    "manfaatUtama": "Meredakan inflamasi, melancarkan pencernaan, meringankan gejala batuk flu, serta menjaga kesehatan jantung",
    "caraPengolahan": "Haluskan biji buah merica merah matang, campurkan secukupnya ke dalam sup hangat atau olahan masakan herbal sehari-hari.",
    "caraMenanam": "Tanam stek sulur panjat beruas 5-7 buku pada media tanah humus dengan tiang panjatan. Jaga kelembapan di tempat semi-terbuka."
  },
  {
    "no": "24",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Oregano",
    "namaLatin": "Origanum vulgare",
    "bagian": "Daun",
    "manfaatUtama": "Kaya antioksidan, antibakteri (seperti karvakrol dan timol), serta vitamin K, A, dan C. Meredakan peradangan (pada sendi), meredakan batuk & sinus, melancarkan pencernaan & membasmi parasit usus.",
    "caraPengolahan": "Petik daun segar atau keringkan, seduh 1 sdt daun dalam 200 ml air mendidih selama 7 menit. Minum hangat sebagai teh herbal.",
    "caraMenanam": "Tanam stek batang atau semai biji di media porous berpasir dengan drainase sangat baik. Tempatkan di area terkena sinar matahari penuh."
  },
  {
    "no": "25",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Adas",
    "namaLatin": "Foeniculum vulgare",
    "bagian": "Daun, Biji",
    "manfaatUtama": "Mengatasi perut kembung, melancarkan ASI, dan meredakan batuk",
    "caraPengolahan": "Rebus 1 sdt biji adas bersama seiris jahe dalam 250 ml air mendidih selama 10 menit. Minum selagi hangat.",
    "caraMenanam": "Tabur biji langsung di tanah subur gembur kaya bahan organik. Siram 1x sehari dan letakkan di tempat bersinar matahari penuh."
  },
  {
    "no": "26",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Rosemari",
    "namaLatin": "Rosmarinus officinalis",
    "bagian": "Daun",
    "manfaatUtama": "Meningkatkan fungsi otak, mempertajam daya ingat, mengatasi kerontokan rambut, mengurangi stress, kaya Antioksidan, menjaga gula darah, menambah cita rasa masakan",
    "caraPengolahan": "Seduh pucuk daun segar dalam air panas untuk teh pemicu konsentrasi, atau rendam daun dalam minyak zaitun untuk diusapkan ke kulit kepala.",
    "caraMenanam": "Tanam stek pucuk semi-kayu di media tanah berpasir kering porous. Pastikan mendapat sinar matahari penuh dan jangan terlalu sering disiram."
  },
  {
    "no": "27",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Jintan Putih",
    "namaLatin": "Cuminum cyminum",
    "bagian": "Biji",
    "manfaatUtama": "Mengatasi perut kembung, gangguan pencernaan, dan sembelit, meningkatkan imunitas dan mengurangi peradangan, menurunkan berat badan & mengontrol gula darah",
    "caraPengolahan": "Rendam 1 sdt biji jintan putih dalam 1 gelas air semalaman, rebus di pagi hari hingga mendidih, lalu minum saat perut kosong.",
    "caraMenanam": "Semai biji di tanah lempung berpasir subur. Butuh lingkungan hangat berlimpah sinar matahari dan penyiraman secukupnya."
  },
  {
    "no": "28",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Daun Jintan",
    "namaLatin": "Coleus amboinicus / Plectranthus amboinicus",
    "bagian": "Daun",
    "manfaatUtama": "Kaya akan senyawa saponin dan flavonoid, serta sering digunakan untuk meningkatkan stamina, melancarkan ASI, meredakan peradangan, mempercepat penyembuhan luka, dan menjaga vitalitas.",
    "caraPengolahan": "Cuci 7 lembar daun segar, rebus dalam sup ayam sayur atau peras sarinya dan campurkan dengan 1 sdm madu untuk melegakan batuk.",
    "caraMenanam": "Tancapkan stek batang langsung ke tanah kebun atau pot. Sangat mudah berakar, siram 1x sehari di tempat terkena matahari."
  },
  {
    "no": "29",
    "tanggalTanam": "2 Juni 2026",
    "nama": "Binahong",
    "namaLatin": "Anredera cordifolia",
    "bagian": "Daun",
    "manfaatUtama": "Daun memiliki sifat antipiretik (penurun panas) dan antibakteri, buahnya dapat meningkatkan kekebalan tubuh, mencegah anemia, melancarkan pencernaan & membantu mengontrol gula darah, Kulit kayu dan akar dapat menyembuhkan sariawan",
    "caraPengolahan": "Rebus 7-9 lembar daun segar dalam 2 gelas air hingga tersisa 1 gelas, minum 1x sehari untuk pemulihan luka dalam atau pasca operasi.",
    "caraMenanam": "Tanam stek batang atau umbi katak pada tanah subur dengan tiang/pagar rambat. Siram 1x sehari secara teratur."
  },
  {
    "no": "30",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Bawang Dayak",
    "namaLatin": "Eleutherine palmifolia (L.)",
    "bagian": "Umbi Merah",
    "manfaatUtama": "Melancarkan peredaran darah dan menurunkan hipertensi, mengontrol & menurunkan gula darah, melindungi sel-sel tubuh dari kerusakan, melawan penyakit",
    "caraPengolahan": "Cuci 3-5 butir umbi segar, iris tipis, seduh dengan 200 ml air mendidih hingga berwarna merah marun. Minum 2 kali sehari.",
    "caraMenanam": "Tanam siung umbi di tanah gembur bersekam dalam pot/polybag. Siram 1x sehari di pagi hari dan tempatkan di lokasi bersinar matahari penuh."
  },
  {
    "no": "31",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Okra",
    "namaLatin": "Abelmoschus esculentus",
    "bagian": "Buah Muda, Daun & Bunga, Biji",
    "manfaatUtama": "Mengontrol kolesterol, kadar gula darah, melancarkan pencernaan & kaya antioksidan",
    "caraPengolahan": "Iris 2 buah okra muda, rendam dalam 1 gelas air matang di kulkas semalaman, minum air rendaman berlendir tersebut di pagi hari.",
    "caraMenanam": "Tanam biji langsung di tanah subur gembur. Siram secara teratur dan panen buah saat masih berukuran 8-10 cm."
  },
  {
    "no": "32",
    "tanggalTanam": "10 Juni 2026",
    "nama": "Takokak",
    "namaLatin": "Solanum torvum Swartz",
    "bagian": "Buah, Daun, Akar",
    "manfaatUtama": "Bermanfaat mencegah diabetes, menurunkan risiko penyakit jantung, meredakan asam lambung, mengatasi anemia (karena zat besinya), dan menjaga kesehatan mata berkat vitamin A.",
    "caraPengolahan": "Konsumsi 10-15 butir buah segar sebagai lalapan mentah secara rutin, atau rebus buahnya untuk campuran sayur tauco.",
    "caraMenanam": "Semai biji dari buah matang berwarna kuning di tanah kebun terbuka. Sangat tahan panas dan hanya perlu disiram 1x sehari."
  },
  {
    "no": "33",
    "tanggalTanam": "2 Juni 2026",
    "nama": "Terong",
    "namaLatin": "Solanum melongena",
    "bagian": "Buah, Kulit, Daun, Tangkai",
    "manfaatUtama": "Meredakan morning sickness pada ibu hamil, mengurangi & mencegah kaki bengkak, mencegah & mengatasi sembelit, mengontrol berat badan selama hamil, memperkuat imunitas tubuh, mengontrol gula darah & mencegah anemia, memperkuat tulang ibu dan janin",
    "caraPengolahan": "Kukus atau panggang buah terong bersama kulitnya untuk mempertahankan kandungan antioksidan nasunin yang baik bagi otak.",
    "caraMenanam": "Semai biji di tray lalu pindahkan bibit ke pot/bedengan dengan pupuk kandang. Siram teratur 1-2 kali sehari di bawah sinar matahari penuh."
  },
  {
    "no": "34",
    "tanggalTanam": "14 Juni 2026",
    "nama": "Terong Bulat",
    "namaLatin": "Solanum melongena",
    "bagian": "Buah",
    "manfaatUtama": "Menjaga kesehatan jantung, menurunkan kolesterol & menjaga tekanan darah stabil, bagus untuk diet, mencegah diabetes, menghambat pertumbuhan sel kanker, mendukung fungsi otak dari radikal bebas, melancarkan sistem pencernaan & mencegah sembelit.",
    "caraPengolahan": "Konsumsi buah terong bulat mentah segar sebagai lalapan makan atau ditumis cepat dengan bumbu herbal.",
    "caraMenanam": "Tanam dari semaian biji di media tanah gembur subur. Berikan tiang ajir bambu agar tanaman berdiri tegak saat berbuah lebat."
  },
  {
    "no": "35",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Cabe Keriting",
    "namaLatin": "Capsicum annuum L",
    "bagian": "Buah, Daun (untuk pestisida nabati)",
    "manfaatUtama": "Melancarkan sirkulasi darah / mencegah penyumbatan pembuluh darah, meredakan nyeri & radang, meningkatkan sistem imun dalam tubuh & melindungi tubuh dari radikal bebas, & bagus untuk pencernaan yaitu membunuh bakteri penyebab penyakit.",
    "caraPengolahan": "Gunakan buah segar sebagai bumbu masakan untuk melancarkan darah; tumbuk daunnya dan rendam air untuk semprotan pestisida alami.",
    "caraMenanam": "Semai biji kering berkualitas pada media sekam dan kompos. Siram setiap pagi dan tempatkan di bawah terik matahari penuh."
  },
  {
    "no": "36",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Vanili",
    "namaLatin": "Vanilla planifolia",
    "bagian": "Buah Bentuk Polong",
    "manfaatUtama": "Memberikan rasa serta aroma harum pada makanan, Antioksidan dan antibakteri ringan serta meredakan peradangan, menghilangkan bau amis atau anyir pada makanan, aromanya menenangkan",
    "caraPengolahan": "Belah polong buah yang telah difermentasi dan dikeringkan, kerok biji halusnya untuk campuran seduhan minuman relaksasi atau kue.",
    "caraMenanam": "Tanam stek sulur berakar di dekat tiang panjatan atau pohon peneduh dengan media sabut kelapa. Jaga kelembapan tinggi dan naungan 50%."
  },
  {
    "no": "37",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Perila/ Wijen Korea",
    "namaLatin": "Perilla frutescens",
    "bagian": "Daun, Batang, Akar",
    "manfaatUtama": "Melegakan gejala asma, meredakan batuk, & peradangan pada saluran napas. Menjaga kesehatan jantung & kulit, mengurangi kembung atau mual. & meningkatkan imun tubuh",
    "caraPengolahan": "Gunakan daun segar sebagai pembungkus makanan atau seduh daun perila kering dalam air panas untuk teh pelega saluran napas.",
    "caraMenanam": "Semai biji di tanah gembur subur. Siram 1x sehari dan pangkas pucuknya secara berkala agar daun tumbuh lebat."
  },
  {
    "no": "38",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Lengkuas",
    "namaLatin": "Alpinia galanga",
    "bagian": "Rimpang",
    "manfaatUtama": "Mengatasi perut kembung, mual, muntah, mengurangi peradangan & nyeri sendi, bersifat antibakteri & antijamur, melegakan tenggorokan & mengencerkan dahak.",
    "caraPengolahan": "Iris rimpang segar lalu gosokkan pada kulit yang berjamur/panu; atau memarkan 2 ruas lengkuas dan rebus untuk mengatasi kembung.",
    "caraMenanam": "Tanam potongan rimpang tua bertunas di tanah kebun gembur. Siram rutin dan tempatkan di lokasi bersinar matahari terbuka."
  },
  {
    "no": "39",
    "tanggalTanam": "19 Juni 2026",
    "nama": "Cemara",
    "namaLatin": "Casuarina",
    "bagian": "Daun",
    "manfaatUtama": "Menyerap polusi, mengurangi suhu panas, dan menciptakan Ekstrak daun cemara digunakan untuk mendukung sistem kekebalan tubuh, mengurangi stres, serta meredakan gangguan pernapasan",
    "caraPengolahan": "Rebus segenggam daun jarum cemara segar dalam air mendidih, hirup uap hangatnya untuk melegakan hidung tersumbat.",
    "caraMenanam": "Tanam dari bibit cangkok atau biji di tanah berpasir terbuka. Sangat tahan panas terik dan angin kencang."
  },
  {
    "no": "40",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Sirih Gading",
    "namaLatin": "Epipremnum aureum",
    "bagian": "Daun",
    "manfaatUtama": "Pembersih udara alami, penyerap racun berbahaya (seperti formaldehida dan benzena) dari lingkungan sekitar, serta dapat membantu meredakan stres dan memberikan efek menenangkan.",
    "caraPengolahan": "Tanaman diletakkan di dalam pot atau vas air indoor untuk menyerap polutan udara dan menyegarkan ruangan (tidak untuk dikonsumsi).",
    "caraMenanam": "Potong stek batang berakar angin dan tancapkan di media tanah atau vas berisi air bersih. Tempatkan di tempat teduh/semi-indoor."
  },
  {
    "no": "41",
    "tanggalTanam": "14 Juni 2026",
    "nama": "Krokot Mawar / Krokot Sayur",
    "namaLatin": "Portulaca grandiflora / Portulaca oleracea L",
    "bagian": "Daun, Batang Muda, Bunga",
    "manfaatUtama": "Kaya akan kandungan antioksidan, flavonoid, dan efek antiradang untuk kesehatan. Menurunkan kolesterol jahat, mengontrol kadar glukosa, melancarkan pencernaan, mendukung kesehatan penglihatan serta kekuatan tulang.",
    "caraPengolahan": "Rebus sebentar daun dan batang muda krokot sayur untuk dijadikan pecel, urap, atau tumisan sayur kaya Omega-3 alami.",
    "caraMenanam": "Tancapkan potongan batang di tanah berpasir gembur. Pastikan mendapat sinar matahari penuh agar rajin berbunga lebat."
  },
  {
    "no": "42",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Cabe Rawit",
    "namaLatin": "Capsicum frutescens L",
    "bagian": "Buah",
    "manfaatUtama": "Mengurangi nyeri otot & sendi, membakar kalori lebih cepat & merangsang sirkulasi darah, meredakan gangguan pencernaan, sumber Vit C & kaya antioksidan",
    "caraPengolahan": "Konsumsi secukupnya dalam hidangan untuk memacu metabolisme dan membakar lemak tubuh.",
    "caraMenanam": "Tanam biji pada media tanah subur bersekam bakar. Siram setiap pagi dan letakkan di area bersinar matahari penuh."
  },
  {
    "no": "43",
    "tanggalTanam": "21 Juni 2026",
    "nama": "Cabe Gendot",
    "namaLatin": "Capsicum chinense",
    "bagian": "Buah",
    "manfaatUtama": "Meningkatkan metabolisme tubuh, menjaga kesehatan jantung, menurunkan tekanan darah & mengontrol kolesterol serta sebagai sumber antioksidan",
    "caraPengolahan": "Potong buah cabe gendot, tumis bersama hidangan sayuran atau jadikan sambal segar untuk memperlancar sirkulasi darah.",
    "caraMenanam": "Semai biji di media gembur berhumus. Butuh udara sejuk hingga sedang dan sinar matahari yang cukup."
  },
  {
    "no": "44",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Cabe Rawit Merah",
    "namaLatin": "Capsicum frutescens L",
    "bagian": "Buah",
    "manfaatUtama": "Mengurangi nyeri otot & sendi, membakar kalori lebih cepat & merangsang sirkulasi darah, meredakan gangguan pencernaan, sumber Vit C & kaya antioksidan",
    "caraPengolahan": "Haluskan cabe rawit matang secukupnya untuk bumbu perangsang nafsu makan dan penghangat tubuh saat cuaca dingin.",
    "caraMenanam": "Tanam di pot atau bedengan tanah gembur. Berikan pupuk organik setiap 2 minggu dan siram 1x sehari."
  },
  {
    "no": "45",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Kencur",
    "namaLatin": "Kaempferia galanga L.",
    "bagian": "Rimpang, daun dan akar",
    "manfaatUtama": "Meredakan Batuk & Flu karena dapat mengencerkan dahak, mengatasi masalah pencernaan, meredakan nyeri sendi, pegal-pegal dan nyeri haid, dapat menurunkan demam dan menangkal radikal bebas untuk menjaga kesehatan tubuh",
    "caraPengolahan": "Kunyah 2 ruas kencur bersih bersama sejumput garam lalu telan sarinya untuk batuk; atau buat jamu beras kencur hangat.",
    "caraMenanam": "Tanam rimpang bertunas di tanah lempung gembur di tempat semi-teduh. Siram 1x sehari dan hindari genangan air berlebih."
  },
  {
    "no": "46",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Talas Sutra",
    "namaLatin": "Colocasia esculenta L",
    "bagian": "Umbi, Daun",
    "manfaatUtama": "Mencegah sembelit, mengontrol gula darah & menjaga tekanan darah stabil, alternatif diet untuk penurun berat badan, meningkatkan kekebalan tubuh, menjaga kesehatan mata & tubuh",
    "caraPengolahan": "Kukus umbi hingga matang sempurna sebagai camilan sehat berindeks glikemik ramah diabetes.",
    "caraMenanam": "Tanam anakan tunas di tanah gembur basah kaya bahan organik. Siram rutin dan tempatkan di lokasi bersinar matahari penuh."
  },
  {
    "no": "47",
    "tanggalTanam": "18 Juni 2026",
    "nama": "Keladi Tikus",
    "namaLatin": "Caladium / Typhonium flagelliforme",
    "bagian": "Akar, Batang, Daun",
    "manfaatUtama": "Keladi Tikus dapat membantu menjaga kesehatan organ hati dan berpotensi menghambat pertumbuhan sel kanker.",
    "caraPengolahan": "Tumbuk 3 lembar daun bersih keladi tikus, peras sarinya dengan air matang dan minum segera sesuai dosis anjuran herbalis.",
    "caraMenanam": "Tanam umbi anakan di tanah gembur berhumus daun bambu. Tempatkan di tempat teduh dan siram secara teratur."
  },
  {
    "no": "48",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Patah Tulang",
    "namaLatin": "Euphorbia tirucalli",
    "bagian": "Akar, Batang, Ranting dan Getah",
    "manfaatUtama": "Meredakan rematik, mengobati sakit gigi, menyembuhkan bisul, hingga membantu perawatan memar atau bengkak pada tulang",
    "caraPengolahan": "Teteskan 1 tetes getah pada kapas kecil lalu selipkan di lubang gigi yang sakit (hati-hati jangan sampai terkena mata atau tertelan).",
    "caraMenanam": "Tancapkan potongan stek batang di tanah berpasir kering. Sangat tahan panas terik dan cukup disiram seminggu 1-2 kali."
  },
  {
    "no": "49",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Zig-Zag",
    "namaLatin": "Euphorbia tithymaloides",
    "bagian": "Daun, Batang",
    "manfaatUtama": "Tumbuhan ini kaya senyawa seperti flavonoid & beta-sitosterol yang berfungsi sebagai antiradang, pereda nyeri, dan antibakteri.",
    "caraPengolahan": "Tumbuk daun segar hingga halus lalu tempelkan pada bisul atau bagian tubuh yang bengkak/memar.",
    "caraMenanam": "Tancapkan stek batang di tanah pot atau pekarangan. Tumbuh baik di tempat terang dengan penyiraman 2 hari sekali."
  },
  {
    "no": "50",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Betadin/ Jarak Tintir",
    "namaLatin": "Jatropha multifida L",
    "bagian": "Daun, Getah",
    "manfaatUtama": "Mengobati luka & membunuh bakteri penyebab infeksi, meredakan gatal, mengatasi sariawan & gusi bengkak",
    "caraPengolahan": "Patahkan tangkai daun lalu oleskan getah bening kekuningan langsung pada luka sayat baru atau lecet berdarah.",
    "caraMenanam": "Tanam dari biji atau stek batang di tanah gembur kebun. Siram 1x sehari di bawah sinar matahari terbuka."
  },
  {
    "no": "51",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Bayam Jepang/ Horenzo",
    "namaLatin": "Spinacia oleracea L.",
    "bagian": "Daun",
    "manfaatUtama": "Mencegah anemia, peningkatan kesehatan pencernaan, serta penurunan risiko penyakit kronis seperti diabetes dan kanker.",
    "caraPengolahan": "Rebus kilat (blanching) daun horenzo selama 1 menit dalam air mendidih, siram dengan minyak wijen dan kecap asin.",
    "caraMenanam": "Semai biji di media tanah gembur berhumus halus pada tempat sejuk/semi-teduh. Siram 2x sehari dengan semprotan lembut."
  },
  {
    "no": "52",
    "tanggalTanam": "19 Juni 2026",
    "nama": "Pare/ Peria",
    "namaLatin": "Momordica charantia",
    "bagian": "Buah",
    "manfaatUtama": "Menurunkan gula darah, meningkatkan kekebalan tubuh, menyehatkan jantung, menangkal sel kanker & memperlambat pertumbuhannya",
    "caraPengolahan": "Blender 1/2 buah pare muda (buang biji putihnya) bersama perasan jeruk nipis dan sedikit apel untuk jus penurun gula darah.",
    "caraMenanam": "Tanam biji matang di tanah subur dengan para-para atau tiang rambat bambu. Butuh sinar matahari penuh dan penyiraman rutin."
  },
  {
    "no": "53",
    "tanggalTanam": "6 Juni 2026",
    "nama": "Jarak Pagar",
    "namaLatin": "Jatropha curcas",
    "bagian": "Helai Daun dan Tulang Daun",
    "manfaatUtama": "Mengatasi perut kembung, mengurangi nyeri sendi & otot, mempercepat penyembuhan luka, mengatasi sembelit, meredakan sakit gigi berlubang & peradangan gusi",
    "caraPengolahan": "Olesi daun jarak dengan minyak kelapa, layukan di atas api kecil, lalu tempelkan pada perut bayi/anak yang kembung.",
    "caraMenanam": "Tancapkan potongan stek batang berkayu di tanah terbuka. Sangat tahan panas dan kekeringan, siram 2-3 hari sekali."
  },
  {
    "no": "54",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Bayam Merah",
    "namaLatin": "Amaranthus tricolor",
    "bagian": "Daun dan Batangnya",
    "manfaatUtama": "Mencegah risiko kanker, mengatasi anemia, memperbaiki fungsi ginjal, mengurangi gejala asma, sumber kalsium yang baik mencegah pengeroposan tulang, & menjaga kesehatan mata.",
    "caraPengolahan": "Masak daun dan batang muda bayam merah menjadi sayur bening bersama bawang merah dan jagung manis. Konsumsi segera selagi hangat.",
    "caraMenanam": "Tabur biji halus di tanah gembur kaya kompos. Siram 1-2 kali sehari dan panen pada umur 20-25 hari setelah tanam."
  },
  {
    "no": "55",
    "tanggalTanam": "2 Juni 2026",
    "nama": "Kemangi",
    "namaLatin": "Ocimum basilicum",
    "bagian": "Daun, Batang, Akar",
    "manfaatUtama": "Melancarkan pencernaan, mengatasi diare & mengurangi perut kembung, meredakan stres, kaya antioksidan sehingga dapat mengurangi risiko kanker, mengontrol gula darah, meredakan batuk pilek, antibakteri & antijamur serta mencegah keputihan pada wanita",
    "caraPengolahan": "Konsumsi pucuk daun kemangi segar langsung sebagai lalapan makan harian untuk menghilangkan bau badan dan mulut.",
    "caraMenanam": "Semai biji atau tancapkan stek pucuk batang di tanah subur. Siram 1x sehari dan rajin pangkas bunganya agar daun makin rimbun."
  },
  {
    "no": "56",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Melati Gambir/ Melati Musim Panas",
    "namaLatin": "Jasminum officinale",
    "bagian": "Bunga",
    "manfaatUtama": "Aromanya mengurangi ketegangan / kecemasan, menurunkan kolesterol jahat & menyehatkan jantung, sebagai obat penenang & ekspektoran",
    "caraPengolahan": "Seduh 5 kuntum bunga melati gambir segar bersama teh hijau hangat untuk memberikan efek relaksasi penurun stres.",
    "caraMenanam": "Tanam stek batang di tanah gembur subur berpasir. Berikan tiang rambat dan tempatkan di lokasi bersinar matahari penuh."
  },
  {
    "no": "57",
    "tanggalTanam": "2 Juni 2026",
    "nama": "Melati",
    "namaLatin": "Jasminum",
    "bagian": "Bunga, Akar dan Daun",
    "manfaatUtama": "Mengurangi stres dan kecemasan, perawatan kulit dapat melembabkan kulit, menyamarkan kerutan & mencegah penuaan dini, melati juga dapat mengatasi peradangan & infeksi, menyehatkan pencernaan, mengontrol gula darah & dapat membantu menurunkan kolesterol jahat & mencegah pembentukan plak pada pembuluh darah.",
    "caraPengolahan": "Tumbuk daun dan bunganya untuk kompres penurun demam di dahi, atau seduh bunganya menjadi teh wangi aromaterapi.",
    "caraMenanam": "Tanam stek cabang semi-kayu pada tanah subur bersekam bakar. Siram 1x sehari di pagi hari dan berikan sinar matahari penuh."
  },
  {
    "no": "58",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Mawar",
    "namaLatin": "Rosa sp.",
    "bagian": "Bunga",
    "manfaatUtama": "Digunakan dalam perawatan kulit, aromaterapi untuk meredakan stres, pelancar pencernaan, serta pereda nyeri haid",
    "caraPengolahan": "Rebus kelopak bunga mawar bersih dengan api kecil untuk dijadikan air mawar toner wajah, atau seduh kelopak kering sebagai teh pereda nyeri haid.",
    "caraMenanam": "Tanam stek batang berkayu pada tanah gembur kaya pupuk kandang. Siram di bagian media tanah dan pastikan mendapat sinar matahari minimal 6 jam."
  },
  {
    "no": "59",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Bugenvil/ Bunga Kertas",
    "namaLatin": "Bougainvillea spectabilis",
    "bagian": "Mahkota Bunga",
    "manfaatUtama": "Meredakan masalah pernapasan, mengatasi masalah pencernaan, pembersih udara alami",
    "caraPengolahan": "Cuci bersih 10 g seludang bunga bugenvil ungu/merah, rebus dengan 2 gelas air hingga tersisa 1 gelas. Minum hangat saat batuk.",
    "caraMenanam": "Tancapkan stek batang tua di tanah berpasir. Sangat menyukai sinar matahari terik dan kondisi sedikit kering untuk memicu pembungaan."
  },
  {
    "no": "60",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Mengkudu",
    "namaLatin": "Morinda citrifolia",
    "bagian": "Buah, Daun",
    "manfaatUtama": "Menurunkan tekanan darah, kolesterol & trigliserida, merelaksasi pembuluh darah, mengurangi nyeri & radang, antibakteri & antiseptik",
    "caraPengolahan": "Peras buah mengkudu matang yang telah empuk, saring airnya, tambahkan sedikit madu dan air hangat. Minum di pagi hari.",
    "caraMenanam": "Semai biji dari buah matang di tanah kebun terbuka. Sangat adaptif dan tahan terhadap berbagai kondisi tanah."
  },
  {
    "no": "61",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Pukul Empat",
    "namaLatin": "Mirabilis jalapa",
    "bagian": "Akar, Daun, Biji",
    "manfaatUtama": "Perawatan kulit dan mengobati bisul serta luka bakar, meredakan radang tenggorokan & amandel, pewarna alami & bahan pembuatan kosmetik bedak",
    "caraPengolahan": "Buka biji hitamnya, ambil tepung putih di dalamnya, campur sedikit air mawar dan oleskan pada jerawat atau bisul.",
    "caraMenanam": "Tanam biji hitam keras langsung di tanah gembur. Siram 1x sehari, tanaman akan mekar bunganya setiap sore hari."
  },
  {
    "no": "62",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Sambang Darah",
    "namaLatin": "Excoecaria cochinchinensis",
    "bagian": "Daun",
    "manfaatUtama": "Menghentikan pendarahan, mimisan, muntah darah, & pendarahan setelah melahirkan. Mengobati disentri, eksim/ gatal & gigitan serangga. Meredakan gangguan pernapasan & batuk rejan",
    "caraPengolahan": "Tumbuk 5 lembar daun segar, peras airnya untuk diminum 1 sdm guna menghentikan pendarahan, ampasnya ditempelkan pada luka luar.",
    "caraMenanam": "Tanam stek batang di tanah humus subur. Tempatkan di tempat bersinar matahari penuh agar bagian bawah daun berwarna merah cerah."
  },
  {
    "no": "63",
    "tanggalTanam": "10 Juni 2026",
    "nama": "Walisongo Padi/ Pohon Gurita",
    "namaLatin": "Schefflera actinophylla",
    "bagian": "Daun",
    "manfaatUtama": "Mentralisir racun atau polusi udara, mengatasi luka bakar",
    "caraPengolahan": "Lumatkan daun segar lalu tempelkan pada kulit yang memar terbentur atau luka bakar ringan.",
    "caraMenanam": "Tanam stek batang atau cangkok pada pot tanah gembur. Cocok di area semi-teduh hingga terbuka, siram 2 hari sekali."
  },
  {
    "no": "64",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Gempur Batu",
    "namaLatin": "Strobilanthes crispus",
    "bagian": "Daun",
    "manfaatUtama": "Mengatasi diare, menurunkan kadar gula darah, mengatasi batu ginjal, menurunkan kadar kolesterol, menyembuhkan luka dan mencegah kanker",
    "caraPengolahan": "Rebus 7 lembar daun kering/segar dalam 3 gelas air hingga tersisa 1,5 gelas. Minum 2 kali sehari secara teratur.",
    "caraMenanam": "Tancapkan stek batang di tanah lembap kaya bahan organik. Siram 1-2 kali sehari di tempat yang cukup terkena sinar matahari."
  },
  {
    "no": "65",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Daun Jawer Kotok Ungu/ Miana",
    "namaLatin": "Coleus scutellarioides",
    "bagian": "Daun",
    "manfaatUtama": "Daun herbal ini kaya akan senyawa alami berkhasiat sebagai antiradang & antibakteri. Membantu mengobati wasir (ambeien), meredakan gejala batuk, menurunkan demam & bisul atau radang telinga",
    "caraPengolahan": "Rebus 10 lembar daun miana ungu bersama 1 ruas kunyit dalam 2 gelas air hingga tersisa 1 gelas untuk diminum bagi penderita wasir.",
    "caraMenanam": "Tancapkan stek pucuk batang di tanah subur gembur. Sangat mudah tumbuh, butuh sinar matahari penuh agar warna daun ungu pekat."
  },
  {
    "no": "66",
    "tanggalTanam": "19 Juni 2026",
    "nama": "Dadap Serep",
    "namaLatin": "Erythrina subumbrans",
    "bagian": "Daun",
    "manfaatUtama": "Meredakan panas pada bayi dan balita, meredakan nyeri otot dan peradangan, mengatasi gangguan tidur, melancarkan ASI & menstruasi, meredakan gatal atau iritasi kulit ringan, air rebusannya mengatasi masalah pencernaan",
    "caraPengolahan": "Remas-remas daun dadap serep dengan sedikit air hingga lemas berbusa lembut, tempelkan di dahi dan perut anak yang demam.",
    "caraMenanam": "Tanam stek cabang berkayu di tanah kebun terbuka. Siram rutin pada awal tanam hingga berakar kuat."
  },
  {
    "no": "67",
    "tanggalTanam": "2 Juni 2026",
    "nama": "Kayu Putih",
    "namaLatin": "Melaleuca leucadendra",
    "bagian": "Daun, Ranting",
    "manfaatUtama": "Meredakan masalah pencernaan seperti perut kembung, mual & sakit perut, melegakan pernapasan, meredakan gatal & nyeri ringan, antibakteri & antijamur, menghangatkan tubuh",
    "caraPengolahan": "Rebus daun segar dalam air mendidih lalu hirup uap hangatnya untuk melegakan hidung tersumbat dan dada sesak.",
    "caraMenanam": "Tanam dari bibit biji atau cangkok di tanah terbuka bersinar matahari penuh. Tahan genangan maupun kemarau panjang."
  },
  {
    "no": "68",
    "tanggalTanam": "10 Juni 2026",
    "nama": "Sambung Nyawa",
    "namaLatin": "Gynura procumbens",
    "bagian": "Daun, Umbi",
    "manfaatUtama": "Meredakan radang, mengurangi nyeri rematik / bengkak, menurunkan tekanan darah, mengontrol gula darah & menjaga kesehatan jantung, melindungi lapisan lambung & meredakan tungkak lambung & menghambat penyebaran sel kanker",
    "caraPengolahan": "Makan 3-5 lembar daun segar langsung sebagai lalapan harian pagi dan sore untuk menjaga tekanan darah stabil.",
    "caraMenanam": "Tancapkan stek batang di tanah gembur berkompos. Tempatkan di area semi-teduh agar daun tumbuh renyah dan segar."
  },
  {
    "no": "69",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Ekor Kucing",
    "namaLatin": "Acalypha hispida",
    "bagian": "Daun, Akar, Bunga",
    "manfaatUtama": "Mengobati bisul, bengkak, dan mempercepat penyembuhan luka. Masalah saluran pernapasan",
    "caraPengolahan": "Tumbuk bunga merahnya bersama daun segar, lalu tempelkan pada luka berdarah untuk mempercepat pembekuan darah.",
    "caraMenanam": "Tanam stek batang semi-kayu pada tanah gembur subur. Siram 1x sehari di tempat dengan sinar matahari penuh."
  },
  {
    "no": "70",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Ganda Rusa/ Gadaruso",
    "namaLatin": "Justicia gendarussa Burm. f.",
    "bagian": "Daun, Akar",
    "manfaatUtama": "Meredakan nyeri & pembengkakan, mengatasi masalah pencernaan & pernapasan, alternatif alat kontrasepsi alami bagi pria, mengobati bisul, borok & koreng",
    "caraPengolahan": "Layukan daun bersama sedikit minyak kelapa di atas api kecil, lalu balurkan pada persendian yang terkilir atau bengkak rematik.",
    "caraMenanam": "Tanam stek batang di pagar pekarangan. Sangat adaptif dan tahan terhadap sinar matahari terik sepanjang hari."
  },
  {
    "no": "71",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Espicia/ Daun Beludru",
    "namaLatin": "Episcia cupreata",
    "bagian": "Daun",
    "manfaatUtama": "Membantu menyerap polutan berbahaya di udara seperti formaldehida dan benzena sehingga kualitas udara lebih sehat",
    "caraPengolahan": "Ditanam sebagai tanaman hias gantung indoor untuk memurnikan udara ruangan (tidak untuk dikonsumsi).",
    "caraMenanam": "Tanam stolon anakan di media porous (sekam bakar dan cocopeat). Wajib ditempatkan di area teduh tanpa sinar matahari langsung."
  },
  {
    "no": "72",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Kembang Turi",
    "namaLatin": "Sesbania grandiflora",
    "bagian": "Bunga, Daun, Kulit Batang, Akar",
    "manfaatUtama": "Bunga (Kembang Turi) mengobati sariawan, meredakan demam, mencegah diare, menurunkan tekanan darah, & melancarkan ASI. Daun Turi menjaga kesehatan mata, meningkatkan kekebalan tubuh, menurunkan kolesterol & mengontrol gula darah. Kulit Batang & Akar meredakan batuk berdahak, nyeri sendi /pegal linu, & menyembuhkan luka",
    "caraPengolahan": "Buang putik tengah bunga turi, cuci bersih lalu rebus atau kukus sebagai lalapan pecel bernutrisi tinggi.",
    "caraMenanam": "Tanam biji polong tua langsung di tanah kebun. Cepat tumbuh tinggi dan menyukai sinar matahari penuh."
  },
  {
    "no": "73",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Air Mata Pengantin",
    "namaLatin": "Antigonon leptopus",
    "bagian": "Bunga, Daun, Batang",
    "manfaatUtama": "Mengandung antioksidan, flavonoid, & tanin yang berkhasiat sebagai antiinflamasi, membantu menyembuhkan luka, serta melindungi fungsi hati. Bunganya untuk menghias puding atau salad.",
    "caraPengolahan": "Petik bunga merah muda segar untuk campuran salad sayur sehat atau digoreng krispi sebagai camilan kaya antioksidan.",
    "caraMenanam": "Tanam stek batang atau semai biji di dekat pagar atau kawat rambatan. Sangat tahan panas dan disukai lebah madu."
  },
  {
    "no": "74",
    "tanggalTanam": "15 Juni 2026",
    "nama": "Turi Merah",
    "namaLatin": "Sesbania grandiflora",
    "bagian": "Bunga, Daun, Kulit Batang, Akar",
    "manfaatUtama": "Mengatasi peradangan mulut, sariawan dan menjaga daya tahan tubuh, mengontrol kolesterol & mencegah diabetes, melancarkan ASI, meredakan radang & demam, mengatasi masalah pencernaan, mendukung kesehatan reproduksi wanita",
    "caraPengolahan": "Kukus kelopak bunga merah untuk lalapan, atau rebus kulit batangnya sebesar ibu jari dengan 1 gelas air untuk obat sariawan.",
    "caraMenanam": "Tanam biji tua di tanah terbuka. Siram teratur hingga pohon tumbuh kokoh dan rajin menghasilkan bunga."
  },
  {
    "no": "75",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Kecipir",
    "namaLatin": "Psophocarpus tetragonolobus",
    "bagian": "Polong Muda (Buah), Pucuk Daun Muda, Umbi Akar",
    "manfaatUtama": "Kaya akan protein, vitamin C, dan serat. Melancarkan pelancaran sistem pencernaan, peningkatan imunitas tubuh, kontrol gula darah, serta dukungan nutrisi yang sangat baik untuk ibu hamil",
    "caraPengolahan": "Rebus polong muda bersayap selama 5 menit, nikmati sebagai lalapan pecel renyah kaya asam folat.",
    "caraMenanam": "Rendam biji dalam air hangat semalam, tanam di bedengan dengan tiang panjat bambu di bawah sinar matahari penuh."
  },
  {
    "no": "76",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Sirsak",
    "namaLatin": "Annona muricata",
    "bagian": "Buah, Daun, Biji (pestisida nabati)",
    "manfaatUtama": "Membantu meredakan nyeri yang terkait dengan artritis dan rematik, dapat menurunkan demam, mengatasi masalah diare, meningkatkan sistem kekebalan tubuh, merangsang produksi ASI pada ibu menyusui.",
    "caraPengolahan": "Rebus 10 lembar daun sirsak tua dalam 3 gelas air hingga tersisa 1 gelas. Minum hangat di malam hari untuk asam urat.",
    "caraMenanam": "Semai biji buah matang di polybag lalu pindahkan ke tanah terbuka setelah bibit mencapai tinggi 30 cm."
  },
  {
    "no": "77",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Kamboja Jepang",
    "namaLatin": "Adenium obesum",
    "bagian": "Bunga",
    "manfaatUtama": "Mempunyai sifat antiinflamasi, digunakan untuk meredakan bengkak, memar, nyeri rematik, hingga sakit kepala",
    "caraPengolahan": "Haluskan kuntum bunga segar, lalu oleskan ampasnya pada bisul luar atau memar bengkak.",
    "caraMenanam": "Tanam di pot dengan media pasir malang dan sekam bakar berpori. Berikan sinar matahari terik 100% dan siram 3-4 hari sekali."
  },
  {
    "no": "207",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Labu Kuning",
    "namaLatin": "Cucurbita moschata",
    "bagian": "Daging Buah",
    "manfaatUtama": "Menjaga kesehatan mata, melancarkan pencernaan, dan meningkatkan daya tahan tubuh Bunga",
    "caraPengolahan": "Kukus daging buah labu hingga lembut untuk pure makanan pendamping atau sup sehat penyejuk lambung.",
    "caraMenanam": "Tanam biji labu kering di bedengan tanah gembur luas. Siram 1x sehari di bawah sinar matahari penuh."
  },
  {
    "no": "78",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Hujan Emas",
    "namaLatin": "Galphimia glauca",
    "bagian": "Daun, Bunga",
    "manfaatUtama": "Membantu mengatasi gejala alergi, asma, malaria, demam, disentri juga dapat meredakan kecemasan /stres.",
    "caraPengolahan": "Keringkan bunga dan daunnya, seduh 1 sdt bahan kering dengan 200 ml air mendidih sebagai teh pereda asma dan penenang.",
    "caraMenanam": "Tanam stek batang semi-kayu di tanah gembur subur. Sangat menyukai sinar matahari penuh agar berbunga kuning lebat."
  },
  {
    "no": "79",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Pacar Air/ Pacar Banyu",
    "namaLatin": "Impatiens balsamina L",
    "bagian": "Akar, Daun, Biji",
    "manfaatUtama": "Ekstrak daun & batangnya efektif menghambat pertumbuhan bakteri dan jamur, & digunakan untuk membantu penyembuhan luka & bisul, mengatasi bengkak dan nyeri, rebusan bijinya secara tradisional dipercaya dapat membantu melancarkan haid yang terlambat dan mengatasi nyeri saat persalinan.",
    "caraPengolahan": "Tumbuk bunga dan daun segar lalu balurkan pada kuku yang terkena jamur atau bagian kulit yang bisul.",
    "caraMenanam": "Tabur bijinya di tanah basah gembur kaya humus. Siram 2x sehari agar tanah tidak mengering."
  },
  {
    "no": "80",
    "tanggalTanam": "14 Juni 2026",
    "nama": "Lavender",
    "namaLatin": "Lavandula",
    "bagian": "Bunga, Pucuk Bunga",
    "manfaatUtama": "Mengontrol gula darah, menurunkan kolesterol, meningkatkan imun tubuh, mencegah kanker, menghambat pertumbuhan sel kanker, mencegah tanda-tanda penuaan dini & melindungi kulit dari kerusakan akibat sinar UV",
    "caraPengolahan": "Seduh 1 sdt bunga lavender kering dengan air panas untuk teh relaksasi insomnia, atau taruh bunga kering di dekat bantal.",
    "caraMenanam": "Tanam stek pucuk di media pasir berdrainase sangat lancar. Tempatkan di area terkena matahari penuh dengan sirkulasi udara baik."
  },
  {
    "no": "81",
    "tanggalTanam": "10 Juni 2026",
    "nama": "Tapak Dara",
    "namaLatin": "Catharanthus roseus",
    "bagian": "Daun, Bunga",
    "manfaatUtama": "Membantu menurunkan gula darah, meredakan tekanan darah tinggi, dan menyembuhkan luka",
    "caraPengolahan": "Rebus 5-7 lembar daun segar dalam 2 gelas air hingga tersisa 1 gelas, saring dan minum 1x sehari (hindari dosis berlebihan).",
    "caraMenanam": "Semai biji atau tancap stek batang di tanah berpasir. Sangat tahan terhadap terik matahari dan cuaca panas."
  },
  {
    "no": "82",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Marygold / Gemintir",
    "namaLatin": "Tagetes / Calendula officinalis",
    "bagian": "Bunga",
    "manfaatUtama": "Mengandung senyawa anti-inflamasi yang efektif meredakan iritasi kulit, eksim, dan jerawat. Biasanya diekstrak menjadi minyak atau teh herbal untuk mempercepat penyembuhan luka dan menjaga kesehatan mata.",
    "caraPengolahan": "Keringkan kelopak bunga oranyenya, seduh 1 sdm kelopak kering dalam 200 ml air panas sebagai teh kaya antioksidan mata.",
    "caraMenanam": "Semai biji bunga kering di tanah subur gembur. Siram 1x sehari di bawah sinar matahari terbuka 100%."
  },
  {
    "no": "83",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Rosiana / Pacar Cina",
    "namaLatin": "Aglaia odorata Lour.",
    "bagian": "Bunga, Daun",
    "manfaatUtama": "Antimikroba alami efektif melawan jamur patogen. Melancarkan peredaran darah, meredakan perut kembung hingga pemulihan memar",
    "caraPengolahan": "Seduh butiran bunga kuning wanginya bersama teh, atau tumbuk daunnya untuk dibalurkan pada bagian tubuh yang memar.",
    "caraMenanam": "Tanam bibit cangkok di tanah gembur subur pekarangan. Siram 1x sehari di tempat semi-terbuka."
  },
  {
    "no": "84",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Rosella",
    "namaLatin": "Hibiscus sabdariffa",
    "bagian": "Kelopak Bunga, Daun, Biji",
    "manfaatUtama": "Menurunkan tekanan darah, kolesterol dan gula darah. Meningkatkan imunitas/ daya tahan tubuh dan sumber antioksidan",
    "caraPengolahan": "Cuci 3-5 kelopak bunga rosella segar (atau 2 kelopak kering), seduh dengan 250 ml air mendidih, tambahkan madu alami.",
    "caraMenanam": "Tanam biji matang di tanah gembur terbuka. Siram 1x sehari dan panen kelopak saat sudah tebal merekah merah."
  },
  {
    "no": "85",
    "tanggalTanam": "10 Juni 2026",
    "nama": "Jengger Ayam",
    "namaLatin": "Celosia argentea / Celosia cristata",
    "bagian": "Bunga, Daun, Biji",
    "manfaatUtama": "Kaya akan antioksidan, flavonoid, dan vitamin C, tanaman ini secara tradisional digunakan sebagai obat herbal untuk mengatasi pendarahan (mimisan, wasir), meredakan peradangan, mengatasi keputihan, hingga pewarna kosmetik",
    "caraPengolahan": "Rebus 15 g bunga jengger ayam kering dengan 2 gelas air hingga tersisa 1 gelas, saring dan minum untuk mengatasi wasir berdarah.",
    "caraMenanam": "Tabur biji halus di media semai gembur. Pindahkan bibit ke tempat bersinar matahari penuh setelah berdaun 4 helai."
  },
  {
    "no": "86",
    "tanggalTanam": "10 Juni 2026",
    "nama": "Nusa Indah Putih",
    "namaLatin": "Mussaenda pubescens",
    "bagian": "Daun, Batang, Akar",
    "manfaatUtama": "Meredakan batuk, bronkitis, influenza, dan radang saluran pernapasan. Mengobati radang usus, radang ginjal, disentri, diare, dan infeksi mata. Mengobati penyakit kuning & keracunan makanan, pelindung liver & mengobati cacingan",
    "caraPengolahan": "Rebus 15 g ranting dan daun bersama 400 ml air hingga tersisa 200 ml, saring dan minum selagi hangat.",
    "caraMenanam": "Tanam stek batang semi-kayu pada tanah berhumus subur. Siram 1x sehari di bawah sinar matahari penuh."
  },
  {
    "no": "87",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Kembang Sepatu",
    "namaLatin": "Hibiscus rosa-sinensis L.",
    "bagian": "Daun, Kelopak Bunga",
    "manfaatUtama": "Kaya akan antioksidan, polifenol, dan flavonoid yang bermanfaat untuk menurunkan tekanan darah (hipertensi), mengontrol kadar kolesterol, membantu menurunkan berat badan, serta menjaga daya tahan tubuh",
    "caraPengolahan": "Remas daun segar dalam air untuk kompres demam; atau seduh kelopak bunganya menjadi teh penurun tekanan darah.",
    "caraMenanam": "Tancapkan potongan stek batang tua di tanah gembur. Sangat menyukai sinar matahari langsung dan penyiraman rutin."
  },
  {
    "no": "88",
    "tanggalTanam": "2 Juni 2026",
    "nama": "Kenanga",
    "namaLatin": "Cananga odorata",
    "bagian": "Bunga",
    "manfaatUtama": "Meredakan stres & cemas, membantu mengatasi gangguan tidur seperti Insomnia, untuk perawatan kulit & wajah, menurunkan tekanan darah dan mengatasi infeksi jamur Daun & Buah (Luar Pagar)",
    "caraPengolahan": "Rebus kuntum bunga kenanga untuk air bilasan mandi penenang pikiran, atau letakkan bunga segar di samping tempat tidur.",
    "caraMenanam": "Tanam dari bibit cangkok di tanah dalam pekarangan. Butuh ruang tumbuh terbuka dan sinar matahari penuh."
  },
  {
    "no": "89",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Bandotan",
    "namaLatin": "Ageratum conyzoides L.",
    "bagian": "Daun, Akar",
    "manfaatUtama": "Obat oles untuk menutup luka sayat & infeksi, mengobati diare & keluhan asam lambung, menurunkan demam, mengusir hama/ pestisida alami",
    "caraPengolahan": "Remas daun segar hingga berair dan berbusa tipis, tempelkan langsung pada luka sayat baru untuk menghentikan pendarahan.",
    "caraMenanam": "Tumbuh liar dari biji terbang, dapat dibudidayakan di segala jenis tanah terbuka dengan sinar matahari penuh."
  },
  {
    "no": "90",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Parijoto",
    "namaLatin": "Medinilla speciosa",
    "bagian": "Buah, Daun",
    "manfaatUtama": "Meningkatkan kesuburan untuk program hamil, meningkatkan kualitas sel telur & sperma. Mengobati sariawan, menurunkan tekanan darah tinggi & baik untuk kesehatan jantung, menjaga daya tahan tubuh, mengatasi diare & pencernaan",
    "caraPengolahan": "Makan buah matang berwarna ungu kemerahan langsung secara segar atau blender bersama madu sebagai jus penyubur kandungan.",
    "caraMenanam": "Tanam stek batang di media tanah berhumus tinggi. Tempatkan di area teduh berhawa sejuk dan siram 1-2 kali sehari."
  },
  {
    "no": "91",
    "tanggalTanam": "10 Juni 2026",
    "nama": "Mint",
    "namaLatin": "Mentha",
    "bagian": "Daun",
    "manfaatUtama": "Mengendurkan otot-otot saluran pencernaan, meredakan kram perut, perut kembung, & gangguan pencernaan lain, melonggarkan saluran pernapasan, meredakan hidung tersumbat & asma ringan, meredakan sakit kepala, meremajakan kulit, melawan bakteri penyebab bau mulut & menjaga kesehatan gigi serta gusi",
    "caraPengolahan": "Petik 5-8 lembar daun mint segar, remas sedikit, seduh dengan teh hangat atau air perasan lemon untuk menyegarkan napas.",
    "caraMenanam": "Tanam sulur berakar di tanah lembap berhumus. Tempatkan di tempat semi-teduh dan siram 1-2 kali sehari."
  },
  {
    "no": "92",
    "tanggalTanam": "10 Juni 2026",
    "nama": "Daun Telinga Kera",
    "namaLatin": "Tradescantia albiflora",
    "bagian": "Daun",
    "manfaatUtama": "Merawat dan memelihara kesehatan fungsi ginjal, melancarkan peredaran darah di dalam tubuh, meringankan nyeri seperti sakit pinggang",
    "caraPengolahan": "Rebus 10 lembar daun bersih dalam 2 gelas air hingga tersisa 1 gelas, saring dan minum airnya selagi hangat.",
    "caraMenanam": "Tancapkan potongan stek batang di pot gantung tanah gembur. Siram 1x sehari di tempat semi-teduh."
  },
  {
    "no": "93",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Kitolod",
    "namaLatin": "Isotoma longiflora / Hippobroma longiflora",
    "bagian": "Bangau, Daun",
    "manfaatUtama": "Meringankan mata merah, iritasi, dan mata belekan, meredakan nyeri pada gigi berlubang, menyembuhkan luka & mencegah infeksi, meredakan gejala asma dan radang tenggorokan",
    "caraPengolahan": "Petik 1 kuntum bunga bersih, celup ke air matang, teteskan 1-2 tetes air dari ujung tangkai bunga ke mata yang iritasi.",
    "caraMenanam": "Semai biji di tanah lembap basah. Sangat cocok di pinggir saluran air atau pot lembap semi-teduh."
  },
  {
    "no": "94",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Insulin",
    "namaLatin": "Smallanthus sonchifolius",
    "bagian": "Daun",
    "manfaatUtama": "Menurunkan gula darah & kolesterol, Kaya antioksidan, menangkal radikal bebas dan melindungi tubuh dari kerusakan sel, menyehatkan pencernaan & serta fungsi liver",
    "caraPengolahan": "Rebus 5 lembar daun insulin segar dalam 2 gelas air hingga tersisa 1 gelas. Minum 1x sehari secara teratur bagi penderita diabetes.",
    "caraMenanam": "Tanam stek tunas anakan batang di tanah gembur kaya kompos. Siram 1x sehari di bawah sinar matahari penuh."
  },
  {
    "no": "95",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Daun 7 Jarum/ Daun 7 Bilah",
    "namaLatin": "Pereskia bleo / Pereskia sacharosa",
    "bagian": "Daun",
    "manfaatUtama": "Menurunkan hipertensi, mengatasi asam urat dan rematik, membantu menurunkan kolesterol, serta meredakan peradangan dan nyeri. Daun ini juga berpotensi sebagai antioksidan dan antikanker",
    "caraPengolahan": "Makan 2-3 lembar daun segar langsung sebagai lalapan mentah, atau seduh daun keringnya dengan air panas.",
    "caraMenanam": "Tanam stek batang di tanah kebun biasa. Sangat tahan panas dan kekeringan, siram 2 hari sekali."
  },
  {
    "no": "96",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Karuk",
    "namaLatin": "Piper sarmentosum",
    "bagian": "Daun",
    "manfaatUtama": "Kaya akan kandungan antioksidan, flavonoid, dan saponin. Daun ini banyak dimanfaatkan meredakan batuk, mengatasi asma, melancarkan pencernaan, menurunkan demam, & meredakan nyeri sendi.",
    "caraPengolahan": "Rebus 5 lembar daun karuk bersama seiris jahe dalam 1 gelas air mendidih. Minum hangat untuk melegakan batuk dan asma.",
    "caraMenanam": "Tanam stek sulur berakar di tanah lembap berhumus di bawah naungan pohon peneduh."
  },
  {
    "no": "97",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Jelantir",
    "namaLatin": "Erigeron sumatrensis",
    "bagian": "Daun",
    "manfaatUtama": "Pereda nyeri pegal linu dan sakit kepala, mengatasi jerawat, cacar & bentol karena gigitan serangga, antiinflamasi & antimikroba, meningkatkan imunitas",
    "caraPengolahan": "Lumatkan daun segar hingga lembut, lalu balurkan pada persendian yang pegal linu atau kulit yang bentol gatal.",
    "caraMenanam": "Tumbuh mudah dari biji di tanah pekarangan terbuka. Tidak memerlukan perawatan rumit."
  },
  {
    "no": "98",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Handeleum / Daun Ungu",
    "namaLatin": "Graptophyllum pictum",
    "bagian": "Daun",
    "manfaatUtama": "Mengurangi pembengkakan, rasa nyeri, & pendarahan pada area anus yang disebabkan oleh wasir, Meredakan nyeri otot & menurunkan demam, mengatasi sembelit, mempercepat penyembuhkan luka",
    "caraPengolahan": "Rebus 7-10 lembar daun ungu segar dengan 3 gelas air hingga tersisa 1,5 gelas. Minum 2 kali sehari secara teratur.",
    "caraMenanam": "Tanam stek batang berkayu di tanah gembur. Butuh sinar matahari penuh agar daun menghasilkan pigmen ungu pekat."
  },
  {
    "no": "99",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Balakacida",
    "namaLatin": "Chromolaena odorata",
    "bagian": "Daun",
    "manfaatUtama": "Mengeringkan luka bakar dan luka gores, meredakan bengkak, nyeri dan iritasi kulit, meredakan diare ringan, menangkal radikal bebas",
    "caraPengolahan": "Remas-remas daun segar hingga berbusa hijau, tempelkan langsung pada luka gores atau lecet agar cepat kering.",
    "caraMenanam": "Tanam stek batang di tanah terbuka. Sangat cepat tumbuh dan adaptif terhadap segala cuaca."
  },
  {
    "no": "100",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Kaca Piring",
    "namaLatin": "Gardenia jasminoides / augusta",
    "bagian": "Daun, Bunga, Buah, Akar",
    "manfaatUtama": "Meredakan demam, mengatasi sariawan, melancarkan pencernaan, dan mempercepat penyembuhan luka bakar",
    "caraPengolahan": "Remas 7 lembar daun muda kaca piring dalam 1 gelas air matang, saring airnya dan tambahkan sedikit madu.",
    "caraMenanam": "Tanam bibit cangkok atau stek batang di tanah subur berhumus. Siram 1x sehari di bawah sinar matahari penuh."
  },
  {
    "no": "101",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Sirih Hijau/ Daun Sirih",
    "namaLatin": "Piper betle L",
    "bagian": "Daun",
    "manfaatUtama": "Sebagai antiseptik & antibakteri, untuk kesehatan mulut dapat mengatasi sariawan, menghilangkan bau mulut & pendarahan gusi, membersihkan organ intim & mencegah keputihan, menghentikan pendarahan pada mimisan & mempercepat pengeringan luka bakar & membantu menyeimbangkan kadar asam lambung & mengurangi kembung",
    "caraPengolahan": "Rebus 5 lembar daun sirih dengan 500 ml air untuk obat kumur bau mulut atau air bilasan pembersih kewanitaan.",
    "caraMenanam": "Tanam stek sulur berakar di tanah gembur dengan tiang rambatan. Siram 1x sehari di tempat semi-terbuka."
  },
  {
    "no": "102",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Brotowali",
    "namaLatin": "Tinospora crispa",
    "bagian": "Daun, Batang",
    "manfaatUtama": "Menurunkan gula darah, meredakan nyeri dan radang, mengatasi demam, rematik, dan nyeri sendi. digunakan sebagai antiseptik alami untuk mencuci luka, meredakan gatal & mengatasi kudis, meningkatkan imunitas & mencegah osteoporosis.",
    "caraPengolahan": "Rebus 10 cm potongan batang brotowali dalam 3 gelas air hingga tersisa 1 gelas. Minum selagi hangat (rasa sangat pahit).",
    "caraMenanam": "Tancapkan potongan batang tua sepanjang 15-20 cm pada tanah di samping pagar rambatan. Sangat tahan banting."
  },
  {
    "no": "103",
    "tanggalTanam": "4 Juni 2026",
    "nama": "Pandan",
    "namaLatin": "Pandanus amaryllifolius",
    "bagian": "Daun, Akar",
    "manfaatUtama": "Meredakan radang sendi & rematik, mengontrol kadar gula darah, membantu menurunkan panas/ demam, membantu menenangkan perut kram & melancarkan sistem pencernaan, membantu mengatasi insomnia.",
    "caraPengolahan": "Rebus 3 lembar daun pandan memar dalam 300 ml air untuk teh wangi penenang saraf sebelum tidur.",
    "caraMenanam": "Tanam anakan tunas berakar di tanah basah lembap. Siram rutin 1-2 kali sehari di tempat semi-terbuka."
  },
  {
    "no": "104",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Andong Hijau",
    "namaLatin": "Cordyline fruticosa",
    "bagian": "Daun",
    "manfaatUtama": "Mengatasi sembelit, menghentikan pendarahan, meredakan wasir/ ambeien, melancarkan buang air kecil, menangkal radikal bebas/ sumber antioksidan",
    "caraPengolahan": "Rebus 5 lembar daun andong segar dalam 2 gelas air hingga tersisa 1 gelas, saring dan minum untuk meredakan wasir.",
    "caraMenanam": "Tancapkan stek batang tegak di tanah kebun. Siram 1x sehari di bawah sinar matahari penuh hingga semi-teduh."
  },
  {
    "no": "105",
    "tanggalTanam": "10 Juni 2026",
    "nama": "Saga",
    "namaLatin": "Abrus precatorius L",
    "bagian": "Daun, Akar",
    "manfaatUtama": "Meredakan batuk berdahak, mengatasi sariawan, menjaga sistem kekebalan tubuh, antibakteri & antioksidan, meningkatkan nafsu makan",
    "caraPengolahan": "Petik daun saga segar, cuci bersih lalu kunyah langsung dan telan sarinya yang manis untuk meredakan sariawan dan batuk.",
    "caraMenanam": "Amplas sedikit kulit bijinya lalu semai di tanah gembur berpagar rambat. Siram 1x sehari."
  },
  {
    "no": "106",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Samagoti / Sidaguri",
    "namaLatin": "Sida rhombifolia L",
    "bagian": "Daun, Akar, Batang, Bunga",
    "manfaatUtama": "Meredakan asam urat, meredakan radang tenggorokan, nyeri otot, & pembengkakan, mendukung kekebalan tubuh & meredakan gejala asma dan infeksi saluran pernapasan.",
    "caraPengolahan": "Rebus 1 tanaman sidaguri utuh (akar, batang, daun) yang telah dicuci bersih dengan 3 gelas air hingga tersisa 1 gelas. Minum hangat.",
    "caraMenanam": "Tanam dari biji atau pindahkan bibit liar ke tanah terbuka. Sangat tahan panas dan kekeringan."
  },
  {
    "no": "107",
    "tanggalTanam": "20 Juni 2026",
    "nama": "Belalai Gajah/ Dandang Gelis",
    "namaLatin": "Clinacanthus nutans",
    "bagian": "Daun",
    "manfaatUtama": "Mengatasi inflamasi, radang tenggorokan, nyeri gigitan serangga, mengontrol gula darah menangkal radikal bebas, mengatasi gangguan pencernaan ringan seperti disentri",
    "caraPengolahan": "Blender 10-15 lembar daun segar bersama 1 buah apel hijau dan air matang dingin untuk jus terapi antioksidan.",
    "caraMenanam": "Tanam stek batang di tanah gembur subur. Siram 1x sehari di bawah sinar matahari terbuka atau semi-teduh."
  },
  {
    "no": "108",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Keji Beling/ Pecah Beling",
    "namaLatin": "Strobilanthes crispus",
    "bagian": "Daun",
    "manfaatUtama": "Mengatasi diare, menurunkan kadar gula darah, mengatasi batu ginjal, menurunkan kadar kolesterol, menyembuhkan luka dan mencegah kanker",
    "caraPengolahan": "Rebus 5-7 lembar daun segar bertekstur kasap dengan 3 gelas air hingga tersisa 1 gelas. Minum 2 kali sehari.",
    "caraMenanam": "Tanam stek batang di tanah lembap gembur. Siram 1-2 kali sehari agar tanaman tidak layu."
  },
  {
    "no": "109",
    "tanggalTanam": "30 Juni 2026",
    "nama": "Kencana Ungu",
    "namaLatin": "Ruellia tuberosa",
    "bagian": "Daun, Akar, Bunga",
    "manfaatUtama": "Mengobati gatal & penyakit kulit, antioksidan & anti inflamasi, meredakan batuk, menurunkan kadar gula darah, serta membantu penyembuhan luka bakar",
    "caraPengolahan": "Rebus akar dan daun keringnya sebagai teh herbal penurun gula darah; daun segar dilumatkan untuk obat luka bakar.",
    "caraMenanam": "Semai biji polong yang meletup di tanah terbuka. Sangat mudah tumbuh di bawah sinar matahari penuh."
  },
  {
    "no": "110",
    "tanggalTanam": "4 Juni 2026",
    "nama": "Cocor Bebek",
    "namaLatin": "Kalanchoe pinnata",
    "bagian": "Daun",
    "manfaatUtama": "Membantu penyembuhan luka & masalah kulit, meredakan sakit kepala ringan hingga sedang & nyeri lainnya, menurunkan demam, mengatasi radang amandel & tenggorokan, mengatasi gangguan pencernaan seperti Maag & Wasir/ Ambein, meredakan radang & kemerahan pada jerawat, serta batuk & Asma",
    "caraPengolahan": "Tumbuk 3-5 lembar daun tebal segar lalu kompreskan di dahi saat demam, atau peras airnya dicampur 1 sdm madu untuk lambung.",
    "caraMenanam": "Letakkan sehelai daun di atas media tanah lembap berpasir hingga tunas baru muncul dari tepi lekukan daun."
  },
  {
    "no": "111",
    "tanggalTanam": "10 Juni 2026",
    "nama": "Nona Makan Sirih",
    "namaLatin": "Clerodendrum thomsoniae",
    "bagian": "Daun , Bunga",
    "manfaatUtama": "Membantu melancarkan saluran kemih/ kencing batu, meredakan peradangan, menurunkan demam & membantu masalah pencernaan, membersihkan udara & menghasilkan oksigen",
    "caraPengolahan": "Rebus 10 g daun segar dalam 2 gelas air hingga tersisa 1 gelas, saring dan minum hangat untuk melancarkan air seni.",
    "caraMenanam": "Tanam stek batang semi-kayu pada tanah gembur berpagar rambatan di bawah sinar matahari sedang hingga penuh."
  },
  {
    "no": "112",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Teh Afrika",
    "namaLatin": "Vernonia amygdalina",
    "bagian": "Daun",
    "manfaatUtama": "Menurunkan gula darah , mengontrol tekanan darah, untuk penderita hipertensi, menurunkan kolesterol dan asam urat, menjaga kesehatan jantung",
    "caraPengolahan": "Rebus 3-5 lembar daun segar dalam 2 gelas air hingga tersisa 1 gelas, minum 1x sehari untuk mengontrol tensi dan gula darah.",
    "caraMenanam": "Tancapkan potongan stek batang di tanah kebun. Tumbuh sangat cepat di tempat bersinar matahari penuh."
  },
  {
    "no": "206",
    "tanggalTanam": "2 Juni 2026",
    "nama": "Sambiloto (Raja Pahit)",
    "namaLatin": "Andrographis paniculata",
    "bagian": "Daun, Batang",
    "manfaatUtama": "Meredakan gejala pilek dan flue, meredakan demam, meningkatkan imunitas tubuh, meredakan & mencegah peradangan, mengontrol diabetes & menurunkan tekanan darah, membantu mengobati kanker. Daun & Buah (Dalam Pagar)",
    "caraPengolahan": "Rebus 10-15 lembar daun sambiloto segar dengan 2 gelas air hingga tersisa 1 gelas. Minum hangat sesudah makan.",
    "caraMenanam": "Semai biji kecilnya di tanah gembur berkompos. Siram 1x sehari di bawah sinar matahari terbuka penuh."
  },
  {
    "no": "113",
    "tanggalTanam": "6 Juni 2026",
    "nama": "Kedondong Cina",
    "namaLatin": "Polyscias fruticosa",
    "bagian": "Daun, Akar",
    "manfaatUtama": "Mengobati luka dan bisul, melancarkan buang air kecil, meredakan peradangan & nyeri, menurunkan kolesterol & meningkatkan imunitas. Daunnya dapat menghilangkan bau badan",
    "caraPengolahan": "Rebus segenggam daun bersih dengan 2 gelas air, minum airnya dan gunakan ampas rebusan untuk membasuh tubuh penghilang bau badan.",
    "caraMenanam": "Tancapkan stek batang pada tanah pot atau pekarangan. Siram 1x sehari di bawah sinar matahari penuh/semi."
  },
  {
    "no": "114",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Daun Kari/ Koja (Salam Koja/ Kari)",
    "namaLatin": "Murraya koenigii",
    "bagian": "Daun",
    "manfaatUtama": "Mengontrol & menurunkan gula darah, mendukung kesehatan jantung, mengatasi masalah pencernaan seperti diare, meningkatkan imunitas, mengatasi flue & demam serta pengganti penyedap alami.",
    "caraPengolahan": "Masukkan daun kari segar ke dalam masakan berkuah/tumis sebagai penyedap herbal sehat, atau seduh daun keringnya sebagai teh.",
    "caraMenanam": "Tanam dari anakan tunas akar di tanah lempung gembur subur. Siram 1x sehari di tempat bersinar matahari penuh."
  },
  {
    "no": "115",
    "tanggalTanam": "4 Juni 2026",
    "nama": "Mangkokan/ Mamanukan",
    "namaLatin": "Polyscias scutellaria",
    "bagian": "Daun",
    "manfaatUtama": "Mengatasi kerontokan rambut, melancarkan ASI, mempercepat penyembuhan luka, serta meredakan peradangan juga sebagai detoksifikasi alami untuk melancarkan saluran pencernaan & mengatasi bau badan",
    "caraPengolahan": "Tumbuk daun segar dan oleskan pada kulit kepala sebagai masker rambut pencegah rontok, atau masak daun mudanya menjadi urap/sayur.",
    "caraMenanam": "Tancapkan stek batang di tanah pekarangan atau pagar. Siram 1x sehari di tempat terang."
  },
  {
    "no": "116",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Cincau",
    "namaLatin": "Cyclea barbata (Cincau hijau)",
    "bagian": "Daun",
    "manfaatUtama": "Melancarkan pencernaan, meredakan panas dalam, menurunkan tekanan darah, mengontrol gula darah.",
    "caraPengolahan": "Remas 20 lembar daun segar dalam 500 ml air matang hangat hingga mengental hijau pekat, saring dan biarkan memadat jadi jeli cincau.",
    "caraMenanam": "Tanam stek batang atau anakan umbi akar pada tanah gembur dengan tiang panjat di tempat semi-teduh."
  },
  {
    "no": "117",
    "tanggalTanam": "10 Juni 2026",
    "nama": "Bidara Arab",
    "namaLatin": "Ziziphus spina-christi L.",
    "bagian": "Daun, Buah, Kulit Kayu, Akar",
    "manfaatUtama": "Menyembuhkan luka terbuka & mengatasi masalah infeksi kulit, meredakan peradangan. Melancarkan buang air besar, mencegah sembelit & me redakan sakit perut, mengontrol gula darah & mengurangi stres serta meningkatkan kualitas tidur",
    "caraPengolahan": "Tumbuk 7 lembar daun bidara segar untuk air bilasan mandi relaksasi, atau rebus daunnya sebagai teh penenang tidur nyenyak.",
    "caraMenanam": "Pecahkan kulit biji kerasnya lalu semai di tanah berpasir kering. Sangat menyukai sinar matahari terik dan tahan kekeringan."
  },
  {
    "no": "118",
    "tanggalTanam": "2 Juni 2026",
    "nama": "Katuk",
    "namaLatin": "Sauropus androgynus",
    "bagian": "Daun",
    "manfaatUtama": "Melancarkan ASI, meningkatkan daya tahan tubuh, meningkatkan produksi sel darah merah, menjaga kepadatan tulang & gigi, menjaga kesehatan lambung yaitu sebagai antiinflamasi / meredakan nyeri, mencegah obesitas & menurunkan kadar gula",
    "caraPengolahan": "Masak daun katuk segar menjadi sayur bening bersama jagung manis atau wortel. Masak hingga daun matang sempurna.",
    "caraMenanam": "Tancapkan potongan stek batang tua secara miring di tanah gembur subur. Siram 1-2 kali sehari."
  },
  {
    "no": "119",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Nanas",
    "namaLatin": "Ananas comosus",
    "bagian": "Buah, Batang/ Bonggol, Kulit Buah, Daun",
    "manfaatUtama": "Melancarkan pencernaan, meringankan nyeri akibat radang tenggorokan, asma, dan mempercepat penyembuhan luka pasca operasi, meningkatkan imunitas, menjaga kesehatan jantung",
    "caraPengolahan": "Makan buah matang bersama bonggol tengahnya yang kaya enzim Bromelain untuk meredakan radang tenggorokan dan sendi.",
    "caraMenanam": "Tanam mahkota pucuk buah (crown) di tanah berpasir gembur. Tempatkan di area bersinar matahari penuh dan siram 2-3 hari sekali."
  },
  {
    "no": "120",
    "tanggalTanam": "2 Juni 2026",
    "nama": "Beluntas",
    "namaLatin": "Pluchea indica (L.) Less",
    "bagian": "Daun",
    "manfaatUtama": "Mengatasi gatal-gatal, eksim & Scabies, mengontrol gula darah & kolesterol, mengatasi bau badan & bau mulut, memperbaiki sistem pencernaan, meredakan nyeri rematik, melindungi organ hati & ginjal dari kerusakan, antibakteri & mempercepat penyembuhan luka",
    "caraPengolahan": "Kukus daun beluntas sebagai lalapan makan atau rebus 10 lembar daun dalam 2 gelas air untuk diminum penghilang bau badan.",
    "caraMenanam": "Tanam stek batang tua di tanah kebun/pagar pekarangan. Tumbuh subur di bawah sinar matahari langsung."
  },
  {
    "no": "121",
    "tanggalTanam": "22 Juni 2026",
    "nama": "Pepaya Thailand / Pepaya Bangkok",
    "namaLatin": "Carica papaya L",
    "bagian": "Buah",
    "manfaatUtama": "Melancarkan pencernaan, meningkatkan kekebalan tubuh, menjaga kesehatan kulit, menjaga kesehatan jantung dan menurunkan kolesterol dan menyehatkan mata",
    "caraPengolahan": "Konsumsi buah matang berdaging tebal manis langsung sebagai pencahar alami dan sumber vitamin C harian.",
    "caraMenanam": "Semai biji kering di media tanah gembur subur berdrainase baik. Siram 1x sehari dan hindari akar tergenang air."
  },
  {
    "no": "122",
    "tanggalTanam": "2 Juni 2026",
    "nama": "Kelor",
    "namaLatin": "Moringa oleifera",
    "bagian": "Daun, Batang",
    "manfaatUtama": "Melancarkan produksi ASI, memperkuat daya tahan tubuh, menjaga kesehatan kulit, mengatasi anemia, mengobati mata merah, mengontrol kadar gula darah, menjaga kesehatan jantung, melindungi tubuh dari bahaya racun arsenik, menghambat pertumbuhan sel kanker",
    "caraPengolahan": "Rebus kilat daun kelor muda ke dalam sayur bening matang (jangan terlalu lama), atau keringkan untuk diseduh sebagai teh kaya nutrisi.",
    "caraMenanam": "Tancapkan potongan stek batang tua (diameter 3 cm) atau semai bijinya di tanah terbuka bersinar matahari penuh."
  },
  {
    "no": "123",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Kayu Manis",
    "namaLatin": "Cinnamomum",
    "bagian": "Kulit Bagian Dalam Batang",
    "manfaatUtama": "Mengontrol gula darah, Kaya Antiinflamasi & Antioksidan, mengurangi peradangan, mengontrol kolesterol & tekanan darah, membantu melawan infeksi bakteri dan jamur, mengatasi perut kembung",
    "caraPengolahan": "Rebus 1 batang kulit kayu manis (5 cm) dalam 250 ml air selama 10 menit, minum hangat sebagai wedang pengontrol gula darah.",
    "caraMenanam": "Tanam dari bibit cangkok di tanah gembur berhumus. Siram secara rutin hingga pohon tumbuh besar dan berkayu tebal."
  },
  {
    "no": "124",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Pepaya",
    "namaLatin": "Carica papaya L",
    "bagian": "Daun, Biji, Buah & Bunga, Getah, Akar",
    "manfaatUtama": "Melancarkan sistem pencernaan, melindungi retina & menjaga kesehatan mata secara keseluruhan, menjaga kesehatan jantung & imunitas, menangkal radikal bebas & menurunkan risiko kanker, meremajakan kulit & menangkal penuaan dini.",
    "caraPengolahan": "Peras daun muda yang diremas dengan sedikit garam untuk jamu penambah nafsu makan dan trombosit; makan buah matangnya untuk pencernaan.",
    "caraMenanam": "Semai biji di tanah subur gembur. Pastikan mendapat sinar matahari penuh dan jangan sampai tanah tergenang becek."
  },
  {
    "no": "125",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Jambu Air",
    "namaLatin": "Syzygium aqueum",
    "bagian": "Buah",
    "manfaatUtama": "Mencegah dehidrasi, meningkatkan kekebalan tubuh, mengontrol gula darah, melancarkan pencernaan & mencegah sembelit",
    "caraPengolahan": "Konsumsi buah segar yang kaya kandungan air untuk rehidrasi tubuh dan menjaga kadar gula darah tetap stabil.",
    "caraMenanam": "Tanam bibit cangkok atau okulasi di tanah subur gembur. Siram 1x sehari dan lakukan pemangkasan dahan berkala."
  },
  {
    "no": "126",
    "tanggalTanam": "19 Juni 2026",
    "nama": "Nanas Merah",
    "namaLatin": "Ananas bracteatus",
    "bagian": "Buah, Batang/ Bonggol, Kulit Buah, Daun",
    "manfaatUtama": "Melancarkan pencernaan, meringankan nyeri akibat radang tenggorokan, asma, dan mempercepat penyembuhan luka pasca operasi, meningkatkan imunitas, menjaga kesehatan jantung Buah Dan Daun",
    "caraPengolahan": "Kupas buah matang lalu potong daging buahnya untuk jus penurun radang; rebus kulit buah bersihnya bersama jahe untuk teh herbal.",
    "caraMenanam": "Tanam mahkota buah di tanah berpasir gembur bersinar matahari penuh. Sangat hemat air, siram 2-3 hari sekali."
  },
  {
    "no": "127",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Daun Salam",
    "namaLatin": "Syzygium polyanthum",
    "bagian": "Daun",
    "manfaatUtama": "Meningkatkan kekebalan tubuh, mencegah batu ginjal, menjaga kadar gula darah, menurunkan kolesterol, mencegah serangan jantung, mengatasi sakit perut, mempercepat penyembuhan luka, mencegah osteoporosis, mencegah pikun & mencegah kanker",
    "caraPengolahan": "Rebus 10 lembar daun salam segar dalam 3 gelas air hingga tersisa 1 gelas. Minum 2 kali sehari untuk asam urat dan kolesterol.",
    "caraMenanam": "Tanam dari bibit biji atau cangkok di pekarangan luas. Butuh sinar matahari penuh dan penyiraman teratur saat tanaman muda."
  },
  {
    "no": "128",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Lampeni",
    "namaLatin": "Ardisia elliptica",
    "bagian": "Daun, Buah",
    "manfaatUtama": "Meredakan sakit perut dan diare, Kaya antioksidan, melawan radikal bebas & mengurangi peradangan, menghambat pertumbuhan sel kanker, mencegah tumor, serta meredakan gejala rematik dan campak, mengatasi gatal pada kulit",
    "caraPengolahan": "Rebus daun dan buah lampeni dengan 2 gelas air hingga tersisa 1 gelas, saring dan minum sarinya untuk meredakan diare.",
    "caraMenanam": "Tanam biji atau stek batang di tanah berhumus subur di area semi-teduh hingga terbuka."
  },
  {
    "no": "129",
    "tanggalTanam": "19 Juni 2026",
    "nama": "Kelapa",
    "namaLatin": "Cocos nucifera",
    "bagian": "Buah, Air",
    "manfaatUtama": "Air Kelapa: Menghidrasi tubuh, mengganti elektrolit yang hilang, menjaga kesehatan jantung, & baik untuk pencernaan & imunitas. Daging Kelapa: Kaya akan serat, vitamin, dan mineral. Diolah menjadi santan, minyak kelapa (kopra), dan bahan baku makanan.",
    "caraPengolahan": "Minum air kelapa muda segar langsung tanpa pemanis untuk detoksifikasi alami dan mengembalikan elektrolit tubuh.",
    "caraMenanam": "Tanam bibit cikal kelapa tua di tanah berpasir terbuka luas bersinar matahari penuh 100%."
  },
  {
    "no": "130",
    "tanggalTanam": "19 Juni 2026",
    "nama": "Kurma",
    "namaLatin": "Phoenix dactylifera",
    "bagian": "Buah/ Daging Buah",
    "manfaatUtama": "Memulihkan tenaga dengan cepat, melancarkan pencernaan, mencegah sembelit, mengontrol tekanan darah & menjaga otot jantung, sumber antioksidan, mencegah Anemia dan memperkuat tulang",
    "caraPengolahan": "Rendam 3-5 butir kurma tanpa biji dalam air matang semalaman (air nabeez), minum airnya dan makan buahnya di pagi hari.",
    "caraMenanam": "Semai biji kurma di tanah berpasir sangat berpori. Butuh sinar matahari terik penuh sepanjang hari dan drainase lancar."
  },
  {
    "no": "131",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Pohon Ajaib",
    "namaLatin": "Synsepalum dulcificum",
    "bagian": "Buah, Biji",
    "manfaatUtama": "Dikenal karena mengandung senyawa miraculin yang mengubah rasa asam dan pahit menjadi manis di lidah. Pengganti gula : Membantu penderita diabetes menikmati makanan asam tanpa tambahan gula. Membantu mengembalikan fungsi pengecap bagi pasien yang mengalami gangguan perasa setelah kemoterapi",
    "caraPengolahan": "Kunyah 1 butir buah matang segar di dalam mulut selama 1 menit sebelum mengonsumsi makanan asam/pahit agar terasa manis alami.",
    "caraMenanam": "Tanam biji segar langsung di media tanah asam (pH 4.5-5.8) berhumus tinggi. Letakkan di tempat semi-teduh dan jaga kelembapannya."
  },
  {
    "no": "132",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Daun Suji",
    "namaLatin": "Dracaena angustifolia",
    "bagian": "Daun",
    "manfaatUtama": "Meredakan nyeri haid, mengatasi masalah pernapasan pada penderita asma, menurunkan kadar kolesterol, meningkatkan sistem kekebalan tubuh",
    "caraPengolahan": "Tumbuk daun suji bersama sedikit air matang lalu peras untuk pewarna hijau alami masakan atau rebus daunnya untuk meredakan nyeri haid.",
    "caraMenanam": "Tancapkan stek batang beruas di tanah gembur subur. Siram 1x sehari di tempat dengan pencahayaan sedang."
  },
  {
    "no": "133",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Kamboja",
    "namaLatin": "Plumeria",
    "bagian": "Bunga, Daun, Getah",
    "manfaatUtama": "Getahnya untuk obat luar seperti membasmi kutil dan bisul, daunnya untuk meredakan nyeri rematik dan radang, serta bunganya sering diekstrak untuk aromaterapi dan perawatan gigi",
    "caraPengolahan": "Oleskan getah batangnya pada kutil atau bisul secara hati-hati; atau seduh bunga keringnya untuk teh kumur sakit gigi.",
    "caraMenanam": "Tanam potongan stek cabang tua di tanah berpasir. Keringkan getah lukanya sebelum menanam dan beri sinar matahari terik."
  },
  {
    "no": "134",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Kemuning",
    "namaLatin": "Murraya paniculata",
    "bagian": "Akar, Kulit Kayu, Bunga",
    "manfaatUtama": "Mengatasi perut kembung, diare, dan melancarkan pencernaan, menurunkan kolesterol, mengatasi jerawat & menghaluskan kulit, mengatasi nyeri & antiinflamasi",
    "caraPengolahan": "Rebus 15 g daun kemuning segar dalam 2 gelas air hingga tersisa 1 gelas, saring dan minum untuk membantu meluruhkan lemak tubuh.",
    "caraMenanam": "Tanam bibit cangkok atau semai bijinya di tanah kebun subur. Siram 1x sehari di bawah sinar matahari penuh."
  },
  {
    "no": "135",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Nangka",
    "namaLatin": "Artocarpus heterophyllus",
    "bagian": "Buah",
    "manfaatUtama": "Buah tropis ini kaya serat, vitamin C, kalium, dan antioksidan. Bagian pohonnya bermanfaat untuk melancarkan pencernaan, menjaga kesehatan jantung, meningkatkan kekebalan tubuh",
    "caraPengolahan": "Masak buah muda menjadi sayur lodeh/gudeg kaya serat, atau rebus biji nangka (beton) dalam air garam untuk camilan padat nutrisi.",
    "caraMenanam": "Semai biji matang di polybag lalu pindahkan ke pekarangan luas terbuka setelah bibit setinggi 50 cm."
  },
  {
    "no": "136",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Daun Ungu",
    "namaLatin": "Graptophyllum pictum",
    "bagian": "Daun, Batang, Bunga",
    "manfaatUtama": "Meredakan wasir, melancarkan pencernaan/ mencegah sembelit, melancarkan haid, meredakan nyeri, mengobati bisul, pembengkakan & mengurangi memar.",
    "caraPengolahan": "Rebus 8 lembar daun ungu segar dengan 3 gelas air hingga tersisa 1 gelas. Minum rutin 2x sehari untuk mengatasi wasir.",
    "caraMenanam": "Tanam stek batang berkayu di tanah gembur subur. Butuh sinar matahari penuh agar warna ungunya keluar sempurna."
  },
  {
    "no": "137",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Sirih Cina",
    "namaLatin": "Peperomia pellucida (L.) Kunth",
    "bagian": "Daun, Batang sukulen",
    "manfaatUtama": "Meredakan asam urat, menurunkan tekanan darah, mengatasi nyeri & sakit kepala, mempercepat penyembuhan luka, meredakan diare & gangguan lambung.",
    "caraPengolahan": "Rebus segenggam herba sirih cina segar dalam 2 gelas air hingga tersisa 1 gelas untuk asam urat, atau makan langsung sebagai lalapan renyah.",
    "caraMenanam": "Tanam anakan herba di tanah lembap berhumus. Sangat menyukai tempat teduh berair dan tidak boleh kekeringan."
  },
  {
    "no": "138",
    "tanggalTanam": "16 Juni 2028",
    "nama": "Kelengkeng",
    "namaLatin": "Dimocarpus longan",
    "bagian": "Buah, Daun",
    "manfaatUtama": "Kaya vitamin C dan antioksidan untuk memprkuat daya tahan tubuh, baik untuk pencernaan, meredakan peradangan, menjaga fungsi jantung agar tetap optimal",
    "caraPengolahan": "Konsumsi buah segar secukupnya untuk menambah energi dan kebugaran tubuh, atau rebus daunnya untuk teh antiinflamasi.",
    "caraMenanam": "Tanam bibit cangkok di tanah gembur subur kaya pupuk kandang. Siram 1x sehari di bawah sinar matahari penuh."
  },
  {
    "no": "139",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Sirih Merah",
    "namaLatin": "Piper crocatum Ruiz & Pav",
    "bagian": "Daun",
    "manfaatUtama": "Meredakan radang sendi & meringankan nyeri, menurunkan gula darah, penyembuhan luka & mempercepat pemulihan luka luar, efektif membasi bakteri penyebab infeksi , menangkal radikal bebas",
    "caraPengolahan": "Rebus 3-5 lembar daun sirih merah segar dalam 2 gelas air hingga tersisa 1 gelas. Minum 1x sehari untuk mengontrol gula darah.",
    "caraMenanam": "Tanam stek sulur berakar di media sekam bakar dan cocopeat. Wajib dinaungi paranet agar daun tidak terbakar sinar matahari langsung."
  },
  {
    "no": "140",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Meniran",
    "namaLatin": "Phyllanthus niruri",
    "bagian": "Daun, Batang",
    "manfaatUtama": "Antioksidan, antibakteri, antiradang, menurunkan gula darah & asam urat, melindungi hati, mengatasi gangguan pencernaan",
    "caraPengolahan": "Rebus 1 genggam herba meniran utuh segar dalam 3 gelas air hingga tersisa 1,5 gelas. Minum 2 kali sehari untuk kekebalan tubuh.",
    "caraMenanam": "Tanam dari biji bulat kecilnya di tanah gembur kebun. Tumbuh sangat mudah di bawah sinar matahari penuh."
  },
  {
    "no": "141",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Zodia",
    "namaLatin": "Evodia suaveolens",
    "bagian": "Daun",
    "manfaatUtama": "Mengusir serangga dan nyamuk Aedes aegypti (penyebab demam berdarah), meredakan demam dan nyeri, menyegarkan ruangan, Antiinflamasi dan Antimikroba",
    "caraPengolahan": "Tanam dalam pot di dekat sirkulasi angin untuk mengusir nyamuk, atau remas daunnya dan oleskan pada kulit sebelum tidur.",
    "caraMenanam": "Tanam stek batang pada tanah pot gembur berpasir. Siram 1x sehari di tempat semi-teduh hingga terbuka."
  },
  {
    "no": "142",
    "tanggalTanam": "18 Juni 2026",
    "nama": "Edamame",
    "namaLatin": "Glycine max (L.) Merrill.)",
    "bagian": "Buah (Polong)",
    "manfaatUtama": "Menjaga kesehatan jantung, menurunkan kadar kolesterol jahat (LDL) di dalam darah, mengontrol gula darah & baik untuk diet, Baik untuk ibu hamil, kandungan asam folat yang tinggi. Menjaga kepadatan tulang dan mencegah osteoporosis",
    "caraPengolahan": "Rebus polong buah muda dalam air mendidih yang diberi sedikit garam selama 5-7 menit, tiriskan dan nikmati bijinya.",
    "caraMenanam": "Tanam biji langsung di bedengan tanah subur gembur. Siram 1-2 kali sehari dan panen pada umur 65-75 hari."
  },
  {
    "no": "143",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Sembukan/ Daun kentur",
    "namaLatin": "Paederia foetida L.)",
    "bagian": "Daun",
    "manfaatUtama": "Mengatasi sembelit, meredakan nyeri sendi dan peradangan, pembengkakan pada kasus rematik, sumber antioksidan, Antibakteri dan Antifungi, membantu penyembuhan luka dan melawan infeksi bakteri",
    "caraPengolahan": "Kukus daun sembukan bersama parutan kelapa dan bumbu botok; aroma menyengat akan hilang saat matang menjadi gurih dan melancarkan pencernaan.",
    "caraMenanam": "Tanam stek sulur batang di pagar pekarangan. Siram 1x sehari di bawah sinar matahari penuh."
  },
  {
    "no": "144",
    "tanggalTanam": "14 Juni 2026",
    "nama": "Ketapang",
    "namaLatin": "Terminalia catappa",
    "bagian": "Daun , Biji/ Buah",
    "manfaatUtama": "Antioksidan alami yang kuat, dapat menghentikan ringan, mengeringkan luka, membantu menurunkan kadar kolesterol, hepatoprotektif/ melindungi hati & merangsang kolagen pada kulit",
    "caraPengolahan": "Rebus daun ketapang kering cokelat untuk air bilasan luka kulit gatal atau penstabil air alami.",
    "caraMenanam": "Semai biji buah kering berserat di tanah terbuka luas. Sangat tahan panas terik dan tumbuh menjadi pohon rindang."
  },
  {
    "no": "145",
    "tanggalTanam": "18 Juni 2026",
    "nama": "Kacang Tanah",
    "namaLatin": "Arachis hypogaea L",
    "bagian": "Buah (Polong)",
    "manfaatUtama": "Menyehatkan jantung, menjaga kesehatan pembuluh darah, mengontrol berat badan, menurunkan kolesterol, mencegah penyakit kronis menekan risiko kanker dan Alzheimer, sumber energi yang baik",
    "caraPengolahan": "Rebus polong kacang tanah segar dalam air garam hingga empuk untuk camilan sumber protein dan lemak tak jenuh.",
    "caraMenanam": "Tanam biji utuh di tanah gembur berpasir agar bakal polong mudah masuk ke tanah. Siram teratur hingga panen 90-100 hari."
  },
  {
    "no": "146",
    "tanggalTanam": "10 Juni 2026",
    "nama": "Karet Kebo/ Karet Merah",
    "namaLatin": "Ficus elastica",
    "bagian": "Daun",
    "manfaatUtama": "Meredakan nyeri & radang, menurunkan tekanan darah & kolesterol, mengurangi bengkak & ruam pada kulit, pemurni udara alami untuk menyerap polutan",
    "caraPengolahan": "Hangatkan sehelai daun di atas api lilin/kompor, lalu tempelkan pada kulit yang memar bengkak atau radang sendi.",
    "caraMenanam": "Tanam dari bibit cangkok di pot atau pekarangan tanah gembur. Siram 2-3 hari sekali di tempat terang."
  },
  {
    "no": "147",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Kenikir",
    "namaLatin": "Cosmos caudatus",
    "bagian": "Daun Muda",
    "manfaatUtama": "Menurunkan gula darah & kolesterol, meringankan gejala nyeri akibat asam urat, membantu fungsi ginjal dan hati dalam menyaring racun dari dalam tubuh & menguatkan tulang",
    "caraPengolahan": "Konsumsi pucuk daun muda segar langsung sebagai lalapan pecel bernutrisi tinggi dan kaya antioksidan.",
    "caraMenanam": "Tabur biji bunga kering di tanah subur gembur. Siram 1x sehari di bawah sinar matahari penuh 100%."
  },
  {
    "no": "148",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Kumis Kucing",
    "namaLatin": "Orthosiphon aristatus",
    "bagian": "Daun",
    "manfaatUtama": "Menjaga kesehatan ginjal dengan membantu melancarkan urine dan mencegah kekambuhan batu ginjal, mengatasi infeksi saluran kemih, menurunkan tekanan darah & mengontrol gula darah.",
    "caraPengolahan": "Rebus 10 lembar daun kumis kucing segar dengan 3 gelas air hingga tersisa 1,5 gelas. Minum hangat 2 kali sehari.",
    "caraMenanam": "Tancapkan potongan stek batang di tanah gembur lembap. Siram 1-2 kali sehari di tempat terbuka bersinar matahari."
  },
  {
    "no": "149",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Rambutan",
    "namaLatin": "Nephelium lappaceum",
    "bagian": "Buah, Daun (meredakan panas tubuh), Kulit Buah",
    "manfaatUtama": "Daun memiliki sifat antipiretik (penurun panas) & antibakteri, buahnya bermanfaat untuk kekebalan tubuh, mencegah anemia, melancarkan pencernaan & membantu mengontrol gula darah, Kulit kayu dan akar dapat menyembuhkan sariawan & menurunkan gejala demam, fungsi ekologis sebagai peneduh pekarangan & meyerap karbon dioksida",
    "caraPengolahan": "Makan daging buah segar kaya vitamin C; tumbuk daunnya dan campur sedikit air untuk kompres penurun demam.",
    "caraMenanam": "Tanam bibit okulasi di tanah lempung subur pekarangan luas. Siram teratur hingga pohon berbuah lebat."
  },
  {
    "no": "150",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Tasbih/ Kana",
    "namaLatin": "Canna indica",
    "bagian": "Rimpang Bunga",
    "manfaatUtama": "Menurunkan panas dan meredakan radang, antioksidan alami, sumber karbohidrat alternatif diolah menjadi tepung yang aman dikonsumsi, pewarna alami untuk kosmetik",
    "caraPengolahan": "Rebus 30 g rimpang segar bersih dalam 2 gelas air hingga tersisa 1 gelas, saring dan minum untuk meredakan panas dalam.",
    "caraMenanam": "Tanam rimpang bertunas di tanah basah kaya bahan organik. Butuh sinar matahari penuh dan penyiraman rutin."
  },
  {
    "no": "151",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Bakung",
    "namaLatin": "Crinum asiaticum",
    "bagian": "Daun, Umbi",
    "manfaatUtama": "Meredakan nyeri otot, mengurangi pembengkakan akibat keseleo, hingga membantu meredakan nyeri rematik berkat kandungan senyawa antiradangnya.",
    "caraPengolahan": "Olesi daun bakung dengan minyak kelapa, layukan di atas api kompor, lalu balutkan pada persendian yang terkilir atau bengkak.",
    "caraMenanam": "Tanam anakan umbi lapis di tanah gembur berpasir. Siram 1x sehari di bawah sinar matahari penuh."
  },
  {
    "no": "152",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Lidah Mertua",
    "namaLatin": "Dracaena trifasciata",
    "bagian": "Daun, Rimpang",
    "manfaatUtama": "Menyaring racun berbahaya di udara, menjaga kelembaban udara, menyerap radiasi, mengusir serangga, menghasilkan oksigen Buah",
    "caraPengolahan": "Diletakkan dalam pot di dalam kamar tidur untuk menyerap polutan udara dan memproduksi oksigen di malam hari.",
    "caraMenanam": "Tanam potongan daun (10 cm) atau anakan rimpang di media pasir malang berpori. Siram cukup 1 minggu sekali."
  },
  {
    "no": "153",
    "tanggalTanam": "13 Juni 2026",
    "nama": "Morning Glory/ Sri Pagi",
    "namaLatin": "Ipomoea purpurea",
    "bagian": "Daun Batang",
    "manfaatUtama": "Melancarkan pencernaan, membantu mengatasi sembelit, dan meredakan radang sendi",
    "caraPengolahan": "Rebus beberapa helai daun segar dengan 2 gelas air hingga tersisa 1 gelas untuk diminum saat sembelit.",
    "caraMenanam": "Tanam biji polong kering di dekat pagar rambatan. Siram 1x sehari di tempat dengan sinar matahari pagi penuh."
  },
  {
    "no": "154",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Belimbing Tanah",
    "namaLatin": "Oxalis barrelieri L",
    "bagian": "Buah, Daun",
    "manfaatUtama": "Menyembuhkan diare, menurunkan demam, mempercepat penyembuhan luka atau infeksi kulit, meredakan flu, serta melancarkan haid.",
    "caraPengolahan": "Rebus seluruh bagian tanaman segar dalam 2 gelas air hingga tersisa 1 gelas, saring dan minum sarinya yang asam menyegarkan.",
    "caraMenanam": "Tanam anakan herba di tanah lembap gembur. Siram 1x sehari di tempat semi-teduh hingga terbuka."
  },
  {
    "no": "155",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Delima",
    "namaLatin": "Punica granatum L.",
    "bagian": "Buah",
    "manfaatUtama": "Kaya akan antioksidan dapat mecegah kanker, menjaga kesehatan jantung, menurunkan kolesterol jahat, mengontrol gula darah, serta mendukung kesehatan kulit, mengurangi radang tenggorokan.",
    "caraPengolahan": "Makan biji buah berair merah segar langsung atau dijus; rebus kulit buah keringnya untuk mengobati diare.",
    "caraMenanam": "Tanam bibit cangkok di tanah gembur berkapur. Siram 1x sehari di bawah sinar matahari penuh 100%."
  },
  {
    "no": "156",
    "tanggalTanam": "4 Juni 2026",
    "nama": "Manggis",
    "namaLatin": "Garcinia mangostana L.",
    "bagian": "Kulit Buah, daun, Kulit Kayu dan akar",
    "manfaatUtama": "Meningkatkan daya tahan tubuh, melawan peradangan, mengontrol gula darah, menjaga kesehatan jantung dan pencernaan, dapat digunakan untuk perawatan / kesehatan kulit karena dapat melawan jerawat dan anti aging",
    "caraPengolahan": "Kerok kulit bagian dalam buah manggis segar, rebus atau blender bersama madu menjadi jus tinggi antioksidan Xanthone.",
    "caraMenanam": "Semai biji matang di media gembur berhumus. Berikan naungan saat bibit muda dan siram teratur."
  },
  {
    "no": "157",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Mahkota Dewa",
    "namaLatin": "Phaleria macrocarpa",
    "bagian": "Daging buah, Daun",
    "manfaatUtama": "Tanaman herbal Papua ini kaya senyawa antioksidan seperti flavonoid, saponin, dan tanin yang dimanfaatkan meredakan gejala asam urat, membantu mengontrol gula darah (diabetes), serta menjaga tekanan darah & kesehatan jantung, meredakan diare",
    "caraPengolahan": "Iris tipis daging buah matang (buang bijinya yang beracun), keringkan di bawah matahari, seduh 3 irisan kering dengan 1 cangkir air mendidih.",
    "caraMenanam": "Semai biji matang di tanah gembur subur. Siram 1x sehari di tempat terbuka bersinar matahari penuh."
  },
  {
    "no": "158",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Tomat Ceri",
    "namaLatin": "Solanum lycopersicum var. cerasiforme",
    "bagian": "Buah",
    "manfaatUtama": "Menjaga kesehatan jantung, perawatan kulit, menjaga kesehatan mata dan kekebalan tubuh, dan baik untuk diet.",
    "caraPengolahan": "Konsumsi buah segar langsung atau masak sebentar dengan minyak zaitun untuk memaksimalkan penyerapan likopen.",
    "caraMenanam": "Semai biji di tray lalu pindahkan bibit ke pot dengan tiang ajir bambu. Siram teratur di bagian tanah di bawah matahari penuh."
  },
  {
    "no": "159",
    "tanggalTanam": "19 Juni 2026",
    "nama": "Tomat",
    "namaLatin": "Solanum lycopersicum",
    "bagian": "Buah",
    "manfaatUtama": "Menurunkan kolesterol jahat dan tekanan darah, melindungi mata dari kerusakan, melawan radikal bebas penyebab kanker, mencegah sembelit, mencegah penuaan dini.",
    "caraPengolahan": "Blender tomat matang bersama sedikit perasan jeruk untuk jus penurun kolesterol dan pencegah penuaan dini.",
    "caraMenanam": "Tanam bibit di tanah subur kaya pupuk kandang. Siram 1-2 kali sehari dan berikan penyangga bambu."
  },
  {
    "no": "160",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Palem",
    "namaLatin": "Arecaceae",
    "bagian": "Daun",
    "manfaatUtama": "Pembersih udara alami yang efektif menyerap polutan, meningkatkan kelembapan ruangan, dan memproduksi oksigen",
    "caraPengolahan": "Ditanam di pekarangan rumah sebagai peneduh alami dan penyerap partikel polusi debu di lingkungan.",
    "caraMenanam": "Tanam bibit anakan di tanah terbuka berpasir subur. Siram 1x sehari di bawah sinar matahari penuh."
  },
  {
    "no": "161",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Markisa",
    "namaLatin": "Passiflora flavicarpa",
    "bagian": "Buah, Biji",
    "manfaatUtama": "Buah ini kaya akan vitamin C, antioksidan, dan serat. Manfaat utamanya meliputi peningkatan imunitas tubuh, pelancaran pencernaan, pencegahan risiko kanker,&perbaikan kualitas tidur.",
    "caraPengolahan": "Belah buah matang, ambil bulirnya, seduh bersama air hangat dan 1 sdm madu untuk diminum sebelum tidur malam.",
    "caraMenanam": "Tanam biji di tanah subur dengan para-para rambat kawat. Siram 1-2 kali sehari di bawah sinar matahari penuh."
  },
  {
    "no": "162",
    "tanggalTanam": "4 Juni 2026",
    "nama": "Jeruk Kimkit",
    "namaLatin": "Citrus japonica",
    "bagian": "Buah, Kulit",
    "manfaatUtama": "Meningkatkan sistem kekebalan tubuh, membantu program diet, baik untuk pencernaan, mengontrol gula darah & menjaga kesehatan tulang serta otot karena kaya Kalium Magnesiun & Kalsium",
    "caraPengolahan": "Makan buah segar utuh bersama kulit manisnya untuk mendapatkan serat tinggi dan minyak atsiri penyegar tenggorokan.",
    "caraMenanam": "Tanam bibit okulasi di pot (tabulampot) dengan media tanah dan pupuk kandang. Siram 1x sehari di tempat terang."
  },
  {
    "no": "163",
    "tanggalTanam": "2 Juni 2026",
    "nama": "Kedondong",
    "namaLatin": "Spondias dulcis",
    "bagian": "Daun, Kulit Batang, Buah, Akar",
    "manfaatUtama": "Meningkatkan imunitas, membantu melancarkan buang air besar dan mencegah sembelit, menstabilkan tekanan darah, mengontrol berat badan, mencegah anemia.",
    "caraPengolahan": "Konsumsi buah segar untuk sumber vitamin C, atau rebus pucuk daun mudanya untuk meredakan diare.",
    "caraMenanam": "Tanam bibit cangkok di pot besar atau tanah kebun. Siram 1x sehari di bawah sinar matahari penuh."
  },
  {
    "no": "164",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Jeruk Nipis",
    "namaLatin": "Citrus aurantiifolia",
    "bagian": "Buah, Daun dan Kulit Buah",
    "manfaatUtama": "Meremajakan kulit, melancarkan pencernaan, meningkatkan sistem kekebalan tubuh, membantu menurunkan berat badan, mengurangi risiko penyakit jantung",
    "caraPengolahan": "Peras 1 buah jeruk nipis, campurkan dengan 1 sdm madu dan air hangat untuk meredakan batuk berdahak dan membuang lemak.",
    "caraMenanam": "Tanam bibit okulasi/cangkok di tanah lempung gembur subur. Siram 1x sehari dan lakukan pemangkasan dahan berkala."
  },
  {
    "no": "165",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Jeruk Lemon",
    "namaLatin": "Citrus limon",
    "bagian": "Buah, Kulit Buah dan Daun",
    "manfaatUtama": "Meningkatkan Imunitas/ daya tahan tubuh, melancarkan pencernaan, menjaga kesehatan kulit, mendukung untuk diet dan menurunkan berat badan, kaya antioksidan & menjaga kesehatan jantung",
    "caraPengolahan": "Iris tipis jeruk lemon, seduh dengan air hangat di pagi hari sebagai infused water pendetoks tubuh.",
    "caraMenanam": "Tanam bibit cangkok di pot dengan media porous. Butuh sinar matahari minimal 6-8 jam sehari dan penyiraman teratur."
  },
  {
    "no": "166",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Mangga",
    "namaLatin": "Mangifera indica",
    "bagian": "Buah, Batang / kayu (untuk kerajinan)",
    "manfaatUtama": "Meningkatkan kekebalan tubuh kaya Vitamin A,C & E, mendukung kesehatan pencernaan & mencegah sembelit, menjaga kesehatan kulit dan kesehatan mata dari paparan sinar biru & kesehatan retina mata",
    "caraPengolahan": "Makan buah matang segar langsung; atau rebus 5 lembar daun mangga muda untuk mengontrol lonjakan kadar gula darah.",
    "caraMenanam": "Tanam bibit okulasi di tanah pekarangan terbuka yang dalam. Siram teratur hingga pohon berakar kuat."
  },
  {
    "no": "167",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Jeruk Purut",
    "namaLatin": "Citrus hystrix",
    "bagian": "Daun dan Buah",
    "manfaatUtama": "Melancarkan pencernaan, mendetoksifikasi darah, mengurangi inflamasi, meningkatkan sistem kekebalan tubuh, mengurangi stres",
    "caraPengolahan": "Rajang halus daun jeruk purut untuk bumbu penyegar masakan; parut kulit buahnya untuk aromaterapi pelega stres.",
    "caraMenanam": "Tanam bibit cangkok di tanah gembur subur. Siram 1x sehari dan beri pupuk kandang setiap bulan."
  },
  {
    "no": "168",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Jeruk Kumkuat",
    "namaLatin": "Citrus japonica",
    "bagian": "Buah, Kulit",
    "manfaatUtama": "Meningkatkan sistem kekebalan tubuh, membantu program diet, baik untuk pencernaan, mengontrol gula darah & menjaga kesehatan tulang serta otot karena kaya Kalium Magnesiun & Kalsium",
    "caraPengolahan": "Makan buah utuh langsung bersama kulit manisnya untuk melegakan tenggorokan serak dan batuk.",
    "caraMenanam": "Tanam di pot tanah gembur bersekam. Tempatkan di area terkena sinar matahari penuh dan siram 1x sehari."
  },
  {
    "no": "169",
    "tanggalTanam": "19 Juni 2026",
    "nama": "Jambu Biji",
    "namaLatin": "Psidium guajava L",
    "bagian": "Buah, Daun, Kulit Batang & akar",
    "manfaatUtama": "Buahnya meningkatkan imunitas & menjaga kesehatan jantung, daunnya meredakan diare, meredakan perut kembung, menurunkan gula darah & membantu pemulihan DBD, akar & kulit batang dimanfaatkan untuk mengobati disentri & meredakan peradangan",
    "caraPengolahan": "Kunyah 3 lembar pucuk daun muda dengan sejumput garam saat diare; blender buah merahnya untuk menaikkan trombosit DBD.",
    "caraMenanam": "Tanam bibit cangkok di tanah terbuka. Siram teratur dan rajin pangkas ranting agar cepat berbunga."
  },
  {
    "no": "170",
    "tanggalTanam": "22 Juni 2026",
    "nama": "Buah Naga",
    "namaLatin": "Hylocereus spp.",
    "bagian": "Buah",
    "manfaatUtama": "Kaya vitamin, serat, & antioksidan, melancarkan pencernaan & meningkatkan kekebalan tubuh, menjaga kesehatan jantung, mencegah anemia, membantu mengontrol gula darah.",
    "caraPengolahan": "Potong buah naga merah matang dan konsumsi langsung atau dijus untuk melancarkan BAB dan mencegah anemia.",
    "caraMenanam": "Tanam stek batang kaktus di dekat tiang panjat beton pada tanah berpasir. Berikan sinar matahari terik penuh dan siram 2-3 hari sekali."
  },
  {
    "no": "171",
    "tanggalTanam": "4 Juni 2026",
    "nama": "Pepaya Carica",
    "namaLatin": "Carica pubescens / Vasconcellea cundinamarcensis",
    "bagian": "Buah",
    "manfaatUtama": "Melancarkan sistem pencernaan, menjaga kesehatan tulang dan gigi, sumber vitamin lengkap A,C & E, kaya antioksidan & dapat menghasilkan kolagen yang baik untuk kulit",
    "caraPengolahan": "Rebus buah carica bersama sedikit gula aren untuk manisan buah segar kaya enzim papain dan serat.",
    "caraMenanam": "Semai biji di tanah gembur beriklim sejuk/sedang. Siram teratur dan jaga drainase media agar tidak becek."
  },
  {
    "no": "172",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Alpukat",
    "namaLatin": "Persea americana",
    "bagian": "Daging/ Buah, Biji dan Daunnya",
    "manfaatUtama": "Menjaga berat badan, mengontrol gula darah, mencegah sembelit, mengontrol tekanan darah, menjaga kesehatan mata dan jantung, mencegah osteoporosis, mencegah kanker, menjaga kesehatan mental, menjaga kesehatan janin dalam kandungan, & mengoptimalkan kesehatan reproduksi",
    "caraPengolahan": "Konsumsi daging buah segar tanpa tambahan gula; rebus 3 lembar daun alpukat tua dengan 2 gelas air untuk penurun tekanan darah.",
    "caraMenanam": "Tanam bibit sambung pucuk di tanah gembur kaya bahan organik di tempat terbuka bersinar matahari penuh."
  },
  {
    "no": "173",
    "tanggalTanam": "14 Juni 2026",
    "nama": "Murbei",
    "namaLatin": "Morus alba",
    "bagian": "Daun, Buah",
    "manfaatUtama": "Mengontrol gula darah & menurunkan kolesterol jahat, mencegah kanker, menghambat pertumbuhan sel kanker, meningkatkan imunitas tubuh, mencegah tanda-tanda penuaan dini & melindungi kulit dari kerusakan akibat sinar UV",
    "caraPengolahan": "Seduh daun murbei kering sebagai teh pengontrol diabetes; makan buah matang kehitamannya untuk sumber antioksidan antosianin.",
    "caraMenanam": "Tancapkan potongan stek batang berkayu di tanah kebun. Rajin pangkas dahan untuk memicu pertumbuhan buah yang lebat."
  },
  {
    "no": "174",
    "tanggalTanam": "10 Juni 2026",
    "nama": "Jeruk Limau",
    "namaLatin": "Citrus amblycarpa",
    "bagian": "Air Perasan dan Kulit",
    "manfaatUtama": "Memperkuat daya tahan tubuh, mendukung produksi kolagen & mencegah penuaan dini, mencegah semeblit, meredakan batuk, Aromaterapi (minyak atsiri dari kulitnya memiliki efek antibakteri & menenangkan).",
    "caraPengolahan": "Peras air buahnya untuk campuran sambal herbal penambah nafsu makan dan penghilang bau amis.",
    "caraMenanam": "Tanam bibit cangkok di tanah gembur subur. Siram 1x sehari di bawah sinar matahari penuh."
  },
  {
    "no": "175",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Srikaya",
    "namaLatin": "Annona squamosa",
    "bagian": "Buah",
    "manfaatUtama": "Mengatur tekanan darah dan menurunkan kadar kolesterol, meningkatkan imunitas, mencegah sembelit, Antiinflamasi, mengobati luka, bisul, kudis, hingga meredakan nyeri sendi, membasmi kutu kepala",
    "caraPengolahan": "Makan daging buah matang manis berbiji untuk nutrisi jantung; tumbuk biji dan daunnya bersama minyak kelapa untuk obat kutu kepala.",
    "caraMenanam": "Semai biji buah matang di polybag lalu pindahkan ke tanah gembur berpasir di bawah sinar matahari penuh."
  },
  {
    "no": "176",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Duwet/ Jamblang",
    "namaLatin": "Syzygium cumini",
    "bagian": "Buah, Biji, daun",
    "manfaatUtama": "Mencegah penyakit kardiovaskular dan menjaga tekanan darah, mengontrol gula darah, mencegah osteoporosis & anemia, memperkuat tulang & gigi, melancarkan pencernaan",
    "caraPengolahan": "Makan buah ungu pekat segar dengan sedikit garam; haluskan biji keringnya menjadi bubuk seduh untuk pengontrol diabetes.",
    "caraMenanam": "Semai biji buah matang di tanah dalam pekarangan terbuka bersinar matahari penuh."
  },
  {
    "no": "177",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Belimbing Tanah Ungu",
    "namaLatin": "Oxalis barrelieri L",
    "bagian": "Buah, Daun",
    "manfaatUtama": "Menyembuhkan diare, menurunkan demam, mempercepat penyembuhan luka atau infeksi kulit, meredakan flu, serta melancarkan haid.",
    "caraPengolahan": "Rebus daun dan buah kecil asamnya dalam 2 gelas air hingga tersisa 1 gelas untuk diminum saat demam atau flu.",
    "caraMenanam": "Tanam anakan herba di tanah gembur lembap. Siram 1x sehari di area semi-teduh."
  },
  {
    "no": "178",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Strawberry",
    "namaLatin": "Fragaria x ananassa",
    "bagian": "Buah",
    "manfaatUtama": "Meningkatkan Imun & melawan infeksi, menurunkan kolesterol & menjaga tekanan darah stabil, megontrol gula darah & melancarkan buang air besar",
    "caraPengolahan": "Konsumsi buah merah segar langsung atau dibuat jus tanpa gula untuk meningkatkan kekebalan dan kesehatan gusi.",
    "caraMenanam": "Tanam anakan sulur stolon di pot tanah gembur bersekam. Siram 1-2 kali sehari dan berikan sinar matahari pagi."
  },
  {
    "no": "179",
    "tanggalTanam": "2 Juni 2026",
    "nama": "Ciplukan",
    "namaLatin": "Physalis angulata",
    "bagian": "Buah, Daun, Akar, Batang",
    "manfaatUtama": "Menurunkan kadar gula darah, meredakan radang & nyeri, menjaga kesehatan jantung karena dapat menurunkan kolesterol jahat (LDL), meningkatkan sistem imun dan menurunkan tekanan darah",
    "caraPengolahan": "Makan buah matang kuning manis langsung; cabut 1 tanaman utuh lalu rebus dengan 3 gelas air hingga tersisa 1 gelas untuk diabetes.",
    "caraMenanam": "Semai biji buah matang di tanah kebun terbuka. Siram 1x sehari di bawah sinar matahari penuh."
  },
  {
    "no": "180",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Anggur",
    "namaLatin": "Vitis vinifera",
    "bagian": "Buah",
    "manfaatUtama": "Menjaga kesehatan jantung, menurunkan tekanan darah, mencegah kanker, meningkatkan fungsi otak, kesehatan kulit dan mata, melancarkan pencernaan, mencegah sembelit",
    "caraPengolahan": "Konsumsi buah segar bersama kulitnya yang kaya antioksidan Resveratrol untuk menjaga kelenturan pembuluh darah.",
    "caraMenanam": "Tanam bibit stek/grafting di tanah porous berpasir dengan para-para rambat atap. Butuh sinar matahari terik dan pemangkasan rutin."
  },
  {
    "no": "181",
    "tanggalTanam": "14 Juni 2026",
    "nama": "Sawo",
    "namaLatin": "Manilkara zapota",
    "bagian": "Buah",
    "manfaatUtama": "Mencegah sembelit dan mendukung fungsi usus, meningkatkan daya tahan tubuh, mencegah anemia, menjaga tekanan darah, sumber energi instan.",
    "caraPengolahan": "Kupas buah sawo matang empuk, konsumsi langsung sebagai sumber energi sehat dan serat pelancar usus.",
    "caraMenanam": "Tanam bibit cangkok di tanah lempung subur. Siram 1x sehari di bawah sinar matahari penuh."
  },
  {
    "no": "182",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Wijaya Kusuma",
    "namaLatin": "Epiphyllum oxypetalum",
    "bagian": "Daun, Bunga",
    "manfaatUtama": "Meredakan gangguan pernapasan, mengobati asma, TBC, batuk, dan radang tenggorokan, merekan peradangan asam urat, menyembuhkan luka & mengatasi masalah kulit seperti jerawat",
    "caraPengolahan": "Rebus 1 kuntum bunga mekar segar dalam 2 gelas air bersama sedikit gula batu hingga tersisa 1 gelas untuk asma dan radang tenggorokan.",
    "caraMenanam": "Tanam potongan daun pipih tua di media sekam bakar dan pasir malang di area teduh beratap/matahari pagi."
  },
  {
    "no": "183",
    "tanggalTanam": "24 Juni 2026",
    "nama": "Pisang Raja",
    "namaLatin": "Musa paradisiaca",
    "bagian": "Buah",
    "manfaatUtama": "Sebagai prebiotik untuk melancarkan buang air besar dan mencegah sembelit, Sumber energi dan menjaga kesehatan jantung serta meningkatkan kekebalan tubuh dan menjaga dari anemia",
    "caraPengolahan": "Konsumsi 1-2 buah pisang raja matang setiap pagi untuk menetralkan asam lambung dan mencukupi kebutuhan kalium.",
    "caraMenanam": "Tanam anakan tunas rebung di tanah lembap gembur kaya kompos di tempat terbuka bersinar matahari penuh."
  },
  {
    "no": "184",
    "tanggalTanam": "18 Juni 2026",
    "nama": "Monstera (hias)",
    "namaLatin": "Monstera deliciosa",
    "bagian": "Daun",
    "manfaatUtama": "Efektif menyerap racun (polutan) di dalam ruangan. Membantu menyegarkan pikiran dan memperbaiki suasana hati.",
    "caraPengolahan": "Diletakkan dalam pot berpenyangga di sudut ruang tamu untuk menyerap polutan formaldehida dan meredakan stres (tidak untuk dimakan).",
    "caraMenanam": "Tanam stek batang berakar angin di media porous (cocochip, pakis, sekam). Tempatkan di area teduh terang."
  },
  {
    "no": "185",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Aglonema Donacarmen (hias)",
    "namaLatin": "Aglaonema sp.",
    "bagian": "Daun",
    "manfaatUtama": "Menyaring polutan udara yang berbahaya, dapat meredakan stres, meningkatkan produktivitas, dan memberikan efek menenangkan pada pikiran.",
    "caraPengolahan": "Diletakkan di pot meja kerja atau teras untuk menyaring racun udara dan menjaga kelembapan ruangan.",
    "caraMenanam": "Pisahkan anakan berakar di media sekam bakar dan kompos. Wajib di tempat teduh tanpa sinar matahari terik langsung."
  },
  {
    "no": "186",
    "tanggalTanam": "19 Juni 2026",
    "nama": "Pucuk Merah",
    "namaLatin": "Syzygium myrtifolium Walp",
    "bagian": "Daun",
    "manfaatUtama": "Kaya antioksidan, penurun gula darah, antibakteri, dan pereda radang.",
    "caraPengolahan": "Keringkan daun pucuk muda merahnya, seduh 1 sdt bahan kering dalam 200 ml air panas sebagai teh kesehatan.",
    "caraMenanam": "Tanam stek pucuk di tanah pekarangan terbuka. Butuh sinar matahari penuh 100% agar pucuk terus berwarna merah terang."
  },
  {
    "no": "208",
    "tanggalTanam": "2 Juni 2026",
    "nama": "Buah Tin",
    "namaLatin": "Ficus carica L",
    "bagian": "Buah, Daun, Getah, Akar",
    "manfaatUtama": "Kaya serat dan antioksidan alami yang bermanfaat melancarkan pencernaan (mengatasi sembelit), menjaga kesehatan jantung, mengontrol kadar gula darah & mencegah pertumbuhan sel kanker.",
    "caraPengolahan": "Makan buah matang segar manis; atau seduh 2 lembar daun tin kering dengan air mendidih untuk teh penurun kadar gula darah.",
    "caraMenanam": "Tanam bibit cangkok di tanah berpasir gembur bersekam. Berikan sinar matahari terik 100% dan siram 1x sehari di pagi hari."
  },
  {
    "no": "187",
    "tanggalTanam": "3 Juni 2026",
    "nama": "Lili Hujan",
    "namaLatin": "Zephyranthes",
    "bagian": "Daun, Umbi",
    "manfaatUtama": "Mengobati pusing, penurun demam, mengatasi susah tidur (insomnia), dan meredakan kejang pada anak",
    "caraPengolahan": "Rebus 10 g umbi bersih dengan 1 gelas air, minum air saringannya; atau lumatkan daunnya untuk kompres penurun demam.",
    "caraMenanam": "Tanam umbi lapis di tanah gembur subur. Siram 1x sehari, bunga akan mekar serempak setelah terkena hujan."
  },
  {
    "no": "188",
    "tanggalTanam": "10 Juni 2026",
    "nama": "Kucai Mini",
    "namaLatin": "Ophiopogon japonicus",
    "bagian": "Daun, Umbi",
    "manfaatUtama": "Kucai Mini digunakan dalam pengobatan tradisional, mengobati berbagai penyakit seperti batuk, radang tenggorokan, dan masalah pencernaan. Meningkatkan kualitas udara dengan menyerap polutan dan menghasilkan oksigen.",
    "caraPengolahan": "Rebus umbi akar kucai mini dengan sedikit gula batu, minum air hangatnya untuk meredakan batuk kering.",
    "caraMenanam": "Pisahkan anakan rumpun lalu tanam di tanah gembur sebagai tanaman penutup tanah di tempat teduh maupun terbuka."
  },
  {
    "no": "189",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Soka Jepang",
    "namaLatin": "Codiaeum variegatum / Ixora",
    "bagian": "Sari (Nektar), Bunga",
    "manfaatUtama": "Memiliki sifat antiinflamasi, meredakan nyeri perut, hingga membantu mengatasi gangguan menstruasi",
    "caraPengolahan": "Seduh bunga soka segar dengan air hangat untuk diminum saat mengalami nyeri kram menstruasi.",
    "caraMenanam": "Tanam stek batang berkayu di tanah kebun. Siram 1x sehari di bawah sinar matahari penuh agar rajin berbunga."
  },
  {
    "no": "190",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Daun Kupu-Kupu/ Tayuman",
    "namaLatin": "Bauhinia purpurea",
    "bagian": "Pucuk Daun (Daun Mudanya)",
    "manfaatUtama": "Antioksidan, menangkal radikal bebas, mengurangi peradangan/ inflamasi atau peradangan, mendukung sistem imun tubuh",
    "caraPengolahan": "Rebus pucuk daun muda sebagai lalapan atau seduh air panas untuk teh antiinflamasi harian.",
    "caraMenanam": "Semai biji polong di tanah pekarangan terbuka. Siram 1x sehari saat bibit muda di bawah sinar matahari penuh."
  },
  {
    "no": "191",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Puring Jeruk",
    "namaLatin": "Codiaeum variegatum",
    "bagian": "Sari (Nektar), Ranting",
    "manfaatUtama": "Mengandung Antibakteri dan antioksidan, sehingga sering digunakan untuk meredakan nyeri perut ringan",
    "caraPengolahan": "Rebus beberapa lembar ranting daun untuk air kompres pereda radang sendi dan perut nyeri.",
    "caraMenanam": "Tanam stek batang tua di tanah gembur. Pastikan mendapat sinar matahari penuh agar corak daun menyala terang."
  },
  {
    "no": "192",
    "tanggalTanam": "19 Juni 2026",
    "nama": "Lili Paris/ Tanaman Laba-Laba",
    "namaLatin": "Chlorophytum comosum",
    "bagian": "Daun",
    "manfaatUtama": "Menyerap racun, meningkatkan kelembaban ruangan, serta membantu mengurangi stres. Kandungan Saponin: Secara medis, tanaman ini mengandung senyawa saponin yang memiliki potensi antibakteri & antioksidan.",
    "caraPengolahan": "Ditanam di pot gantung dalam ruangan atau kamar tidur untuk menyerap 95% racun karbon monoksida udara.",
    "caraMenanam": "Tanam anakan stolon (plantlet) yang menjuntai di tanah pot gembur. Siram 2 hari sekali di tempat teduh."
  },
  {
    "no": "193",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Ludwigia",
    "namaLatin": "Primrose-willow / Ludwigia",
    "bagian": "Batang, Daun",
    "manfaatUtama": "Mengobati diare, disentri, penyakit kuning, dan sebagai diuretik",
    "caraPengolahan": "Rebus 15 g herba segar dalam 2 gelas air hingga tersisa 1 gelas, saring dan minum untuk meredakan disentri dan diare.",
    "caraMenanam": "Tancapkan stek batang di media lumpur basah berair. Pastikan media selalu tergenang air di bawah sinar matahari."
  },
  {
    "no": "194",
    "tanggalTanam": "16 Juni 2026",
    "nama": "Palem Merah",
    "namaLatin": "Cyrtostachys renda",
    "bagian": "Daun",
    "manfaatUtama": "Penyerap polusi udara, serta penjaga kelembapan lingkungan di sekitar rumah.",
    "caraPengolahan": "Ditanam di halaman pekarangan sebagai tanaman penghijauan penyerap debu polusi dan penyejuk udara.",
    "caraMenanam": "Tanam anakan rumpun berpelepah merah di tanah gembur subur kaya air bersinar matahari penuh."
  },
  {
    "no": "195",
    "tanggalTanam": "19 Juni 2026",
    "nama": "Philodendron",
    "namaLatin": "Philodendron",
    "bagian": "Daun",
    "manfaatUtama": "Menyaring racun dan polutan berbahaya di udara seperti formaldehida. Menjaga kelembapan ruangan.",
    "caraPengolahan": "Diletakkan dalam pot indoor untuk menyerap racun udara dan menjaga kelembapan alami ruangan rumah.",
    "caraMenanam": "Tanam stek batang berakar angin di media porous (sekam bakar dan pakis). Tempatkan di area teduh."
  },
  {
    "no": "196",
    "tanggalTanam": "10 Juni 2026",
    "nama": "Tanjung",
    "namaLatin": "Mimusops elengi",
    "bagian": "Akar, Kayu, Daun, Bunga, Buah",
    "manfaatUtama": "Obat demam, diare dan penguat tubuh. Pengharum alami, peneduh lingkungan dan bahan baku furniture",
    "caraPengolahan": "Rebus kulit batangnya untuk obat kumur pereda sakit gigi; keringkan bunganya yang harum untuk pengharum alami ruangan.",
    "caraMenanam": "Semai biji matang di tanah terbuka luas. Tumbuh menjadi pohon peneduh rindang di bawah sinar matahari penuh."
  },
  {
    "no": "205",
    "tanggalTanam": "12 Juni 2026",
    "nama": "Pakis Sayur",
    "namaLatin": "Polypodiophyta",
    "bagian": "Pucuk daun yang muda",
    "manfaatUtama": "Meningkatkan sistem imun tubuh, menjaga kesehatan pencernaan,menurunkan kolesterol, meningkatkan produksi sel darah merah, menjaga kesehatan mata, meningkatkan kesehatan tulang.",
    "caraPengolahan": "Tumis pucuk daun muda melingkar bersama bawang putih dan cabai untuk hidangan sehat kaya zat besi.",
    "caraMenanam": "Pisahkan rumpun anakan di tanah lembap basah berhumus. Wajib di tempat teduh dan sejuk."
  },
  {
    "no": "197",
    "tanggalTanam": "3 Juni 2026",
    "nama": "Pegagan/ Antanan",
    "namaLatin": "Centella asiatica (L.) Urban",
    "bagian": "Daun, Batang, Akar",
    "manfaatUtama": "Mempertajam daya ingat, meredakan kecemasan, melancarkan peredaran darah, mempercepat penyembuhan luka, menurunkan peradangan dan antioksidan untuk menjaga daya tahan tubuh",
    "caraPengolahan": "Blender segenggam daun pegagan segar bersama air matang dan 1 sdm madu untuk minuman penajam memori otak.",
    "caraMenanam": "Tanam sulur stolon berakar di tanah gembur basah berhumus. Siram 1-2 kali sehari di tempat semi-terbuka."
  },
  {
    "no": "198",
    "tanggalTanam": "3 Juni 2026",
    "nama": "Daun Bawang",
    "namaLatin": "Allium fistulosum L",
    "bagian": "Batang semunya yang berwarna putih, Daun",
    "manfaatUtama": "Melawan peradangan dan infeksi, menurunkan kolesterol, melancarkan pencernaan dan mencegah sembelit, mencegah osteoporosis, mengontrol gula darah",
    "caraPengolahan": "Iris tipis batang dan daunnya sebagai taburan sup panas, martabak, atau bumbu penambah imunitas masakan.",
    "caraMenanam": "Tanam sisa potongan bonggol putih berakar (regrow) di pot tanah gembur bersekam. Siram 1x sehari di bawah matahari penuh."
  },
  {
    "no": "199",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Bayam Brazil",
    "namaLatin": "Alternanthera sissoo",
    "bagian": "Daun",
    "manfaatUtama": "Mencegah anemia, meningkatkan kekebalan tubuh, baik untuk ibu hamil dan menyusui karena merangsang produksi ASI, menyehatkan pencernaan, menjaga kesehatan gigi dan tulang",
    "caraPengolahan": "Petik daun keriting segarnya untuk lalapan mentah krispi, salad sayur, atau digoreng tepung krispi renyah.",
    "caraMenanam": "Tancapkan potongan stek batang di tanah gembur subur. Siram 1x sehari, sangat cepat rimbun dalam 3-5 hari."
  },
  {
    "no": "200",
    "tanggalTanam": "19 Juni 2026",
    "nama": "Bawang Merah",
    "namaLatin": "Allium cepa L. var. aggregatum",
    "bagian": "Umbi",
    "manfaatUtama": "Meringankan flu, batuk, & meredakan perut kembung dan demam pada anak, mengontrol gula darah, menjaga kesehatan jantung & mengurangi nyeri serta peradangan",
    "caraPengolahan": "Parut 3 butir bawang merah, campur dengan minyak kayu putih/telon, balurkan pada perut dan punggung anak saat masuk angin/demam.",
    "caraMenanam": "Potong 1/3 ujung atas umbi tua lalu tanam di tanah gembur berpasir. Siram setiap pagi dan panen umur 60-70 hari."
  },
  {
    "no": "201",
    "tanggalTanam": "2 Juni 2026",
    "nama": "Seledri",
    "namaLatin": "Apium graveolens L",
    "bagian": "Daun, Batang, Biji",
    "manfaatUtama": "Menurunkan tekanan darah tinggi, kaya antioksidan & antiinflamasi, bermanfaat untuk sistem pencernaan karena melancarkan pergerakan usus & mencegah sembelit, menghambat pertumbuhan sel kanker, bermanfaat bagi kesehatan tulang & sendi",
    "caraPengolahan": "Blender 3 batang seledri segar bersama 1 buah apel hijau dan air lemon untuk jus alami penurun tekanan darah tinggi.",
    "caraMenanam": "Semai biji halus di tanah gembur berhumus. Berikan naungan dari terik matahari siang dan siram 1-2 kali sehari."
  },
  {
    "no": "202",
    "tanggalTanam": "1 Juni 2026",
    "nama": "Buble Plan/ Balloon Vine",
    "namaLatin": "Cardiospermum halicacabum",
    "bagian": "Daun",
    "manfaatUtama": "Meredakan Iritasi, menenangkan kulit gatal, kemerahan, dan eksim, mengurangi radang & nyeri sendi, menyembuhkan bisul, Antiinflamasi & Antiartritis, mengurangi pembengkakan, mencegah tukak lambung, melancarkan buang air kecil (diuretik), mengobati gangguan pencernaan seperti diare, disentri, memiliki sifat antibakteri dan antivirus",
    "caraPengolahan": "Tumbuk daun segar hingga halus lalu balurkan pada area kulit yang terkena eksim gatal atau persendian yang bengkak.",
    "caraMenanam": "Tanam biji hitam bertanda hati putih di tanah kebun dengan tiang rambatan. Siram 1x sehari di bawah sinar matahari penuh."
  },
  {
    "no": "204",
    "tanggalTanam": "21 Juni 2026",
    "nama": "Daun Ketumbar",
    "namaLatin": "Coriandrum sativum L",
    "bagian": "Daun, Batang, Biji, Akar",
    "manfaatUtama": "Mengotrol kadar gula darah, mengatasi perut kembung, mual, dan sindrom sakit maag (dispepsia), menurunkan kolesterol & tekanan darah, Sumber antioksidan, mengurangi peradangan",
    "caraPengolahan": "Cincang daun segar sebagai bumbu penambah aroma sup/soto; seduh 1 sdt biji ketumbar sangrai dengan air panas untuk meredakan lambung.",
    "caraMenanam": "Pecahkan sedikit biji menjadi 2 bagian lalu semai di tanah gembur berpasir kaya kompos. Siram 1x sehari di tempat terang."
  }
]

# Classification logic exactly matching the user's Javascript
def normalize_text(val):
    s = str(val).lower()
    # normalize NFD
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return s

def has_keyword(text, keyword):
    norm_kw = normalize_text(keyword).strip()
    if " " in norm_kw:
        return norm_kw in text
    pattern = rf"(^|[^a-z0-9]){re.escape(norm_kw)}([^a-z0-9]|$)"
    return bool(re.search(pattern, text))

def classify_plant(plant):
    text = normalize_text(" ".join([
        plant.get("nama", ""),
        plant.get("namaLatin", ""),
        plant.get("bagian", ""),
        plant.get("manfaatUtama", "")
    ]))
    tags = []
    for cat in category_config:
        cat_name = cat["nama"]
        rules = classification_rules.get(cat_name, [])
        if any(has_keyword(text, kw) for kw in rules):
            tags.append(cat_name)
    if not tags:
        tags = ["Umum & Nutrisi"]
    return tags

# Month parsing for Indonesian dates
month_map = {
    "januari": "01",
    "februari": "02",
    "maret": "03",
    "april": "04",
    "mei": "05",
    "juni": "06",
    "juli": "07",
    "agustus": "08",
    "september": "09",
    "oktober": "10",
    "november": "11",
    "desember": "12"
}

def parse_date(date_str):
    if not date_str:
        return "NULL"
    parts = date_str.strip().split()
    if len(parts) == 3:
        day, month_name, year = parts
        m = month_map.get(month_name.lower())
        if m:
            return f"'{year}-{m}-{int(day):02d}'"
    return "NULL"

def sql_escape(val):
    if val is None:
        return "NULL"
    s = str(val).replace("\\", "\\\\").replace("'", "\\'")
    return f"'{s}'"

# Category mapping to IDs
cat_to_id = {cat["nama"]: i + 1 for i, cat in enumerate(category_config)}

# Generate SQL script
lines = []
lines.append("-- ========================================================")
lines.append("-- DATABASE & TABEL TANAMAN HERBAL / TOGA")
lines.append("-- RDBMS: MySQL / MariaDB (InnoDB, UTF-8 Multilingual)")
lines.append("-- Dibuat otomatis dari dataset lokal tanaman herbal")
lines.append("-- ========================================================\n")

lines.append("CREATE DATABASE IF NOT EXISTS `db_tanaman_herbal` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;")
lines.append("USE `db_tanaman_herbal`;\n")

lines.append("-- Nonaktifkan foreign key checks sementara saat setup")
lines.append("SET FOREIGN_KEY_CHECKS = 0;")
lines.append("DROP TABLE IF EXISTS `tanaman_kategori`;")
lines.append("DROP TABLE IF EXISTS `kategori_keyword`;")
lines.append("DROP TABLE IF EXISTS `tanaman`;")
lines.append("DROP TABLE IF EXISTS `kategori`;")
lines.append("DROP VIEW IF EXISTS `v_tanaman_lengkap`;")
lines.append("SET FOREIGN_KEY_CHECKS = 1;\n")

lines.append("-- --------------------------------------------------------")
lines.append("-- 1. TABEL KATEGORI (Master Data Kategori Khasiat)")
lines.append("-- --------------------------------------------------------")
lines.append("""CREATE TABLE `kategori` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `nama` VARCHAR(100) NOT NULL UNIQUE COMMENT 'Nama kategori khasiat',
    `color` VARCHAR(20) NOT NULL DEFAULT '#2d8a55' COMMENT 'Kode warna hex kategori',
    `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='Daftar kategori penyembuhan/khasiat';
""")

lines.append("-- --------------------------------------------------------")
lines.append("-- 2. TABEL KATEGORI_KEYWORD (Rule Kata Kunci Klasifikasi)")
lines.append("-- --------------------------------------------------------")
lines.append("""CREATE TABLE `kategori_keyword` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `kategori_id` INT NOT NULL,
    `keyword` VARCHAR(100) NOT NULL,
    INDEX `idx_kategori_keyword` (`kategori_id`),
    CONSTRAINT `fk_keyword_kategori` FOREIGN KEY (`kategori_id`) 
        REFERENCES `kategori` (`id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='Aturan kata kunci pencocokan kategori';
""")

lines.append("-- --------------------------------------------------------")
lines.append("-- 3. TABEL TANAMAN (Data Utama Tanaman Herbal)")
lines.append("-- --------------------------------------------------------")
lines.append("""CREATE TABLE `tanaman` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `nomor` VARCHAR(20) NOT NULL COMMENT 'Nomor urut / kode registrasi lokal',
    `nama` VARCHAR(150) NOT NULL COMMENT 'Nama umum / lokal tanaman',
    `nama_latin` VARCHAR(150) NULL COMMENT 'Nama ilmiah / latin tanaman',
    `tanggal_tanam` DATE NULL COMMENT 'Tanggal penanaman',
    `bagian` VARCHAR(255) NULL COMMENT 'Bagian yang digunakan (daun, rimpang, dll)',
    `manfaat_utama` TEXT NULL COMMENT 'Khasiat & manfaat pengobatan',
    `cara_pengolahan` TEXT NULL COMMENT 'Petunjuk cara pengolahan/konsumsi',
    `cara_menanam` TEXT NULL COMMENT 'Panduan cara penanaman dan perawatan',
    `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    `updated_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX `idx_nomor` (`nomor`),
    INDEX `idx_nama` (`nama`),
    INDEX `idx_nama_latin` (`nama_latin`),
    FULLTEXT INDEX `ft_pencarian` (`nama`, `nama_latin`, `bagian`, `manfaat_utama`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='Data lengkap tanaman herbal';
""")

lines.append("-- --------------------------------------------------------")
lines.append("-- 4. TABEL TANAMAN_KATEGORI (Relasi Many-to-Many Tanaman & Kategori)")
lines.append("-- --------------------------------------------------------")
lines.append("""CREATE TABLE `tanaman_kategori` (
    `tanaman_id` INT NOT NULL,
    `kategori_id` INT NOT NULL,
    PRIMARY KEY (`tanaman_id`, `kategori_id`),
    INDEX `idx_tk_kategori` (`kategori_id`),
    CONSTRAINT `fk_tk_tanaman` FOREIGN KEY (`tanaman_id`) 
        REFERENCES `tanaman` (`id`) ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT `fk_tk_kategori` FOREIGN KEY (`kategori_id`) 
        REFERENCES `kategori` (`id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='Relasi banyak ke banyak tanaman dan kategori';
""")

lines.append("\n-- ========================================================")
lines.append("-- INSERT DATA MASTER KATEGORI")
lines.append("-- ========================================================")
cat_values = []
for c in category_config:
    cat_values.append(f"({cat_to_id[c['nama']]}, {sql_escape(c['nama'])}, {sql_escape(c['color'])})")
lines.append(f"INSERT INTO `kategori` (`id`, `nama`, `color`) VALUES\n" + ",\n".join(cat_values) + ";\n")

lines.append("-- ========================================================")
lines.append("-- INSERT ATURAN KATA KUNCI (CLASSIFICATION RULES)")
lines.append("-- ========================================================")
kw_values = []
for cat_name, kw_list in classification_rules.items():
    c_id = cat_to_id[cat_name]
    for kw in kw_list:
        kw_values.append(f"({c_id}, {sql_escape(kw)})")
lines.append(f"INSERT INTO `kategori_keyword` (`kategori_id`, `keyword`) VALUES\n" + ",\n".join(kw_values) + ";\n")

lines.append("-- ========================================================")
lines.append("-- INSERT DATA TANAMAN (TOTAL: %d Tanaman)" % len(tanaman_data))
lines.append("-- ========================================================")

plant_values = []
plant_cat_relations = []

for idx, p in enumerate(tanaman_data, start=1):
    plant_id = idx
    nomor = sql_escape(p.get("no"))
    nama = sql_escape(p.get("nama"))
    nama_latin = sql_escape(p.get("namaLatin"))
    tgl_tanam = parse_date(p.get("tanggalTanam"))
    bagian = sql_escape(p.get("bagian"))
    manfaat = sql_escape(p.get("manfaatUtama"))
    pengolahan = sql_escape(p.get("caraPengolahan"))
    menanam = sql_escape(p.get("caraMenanam"))

    plant_values.append(f"({plant_id}, {nomor}, {nama}, {nama_latin}, {tgl_tanam}, {bagian}, {manfaat}, {pengolahan}, {menanam})")

    tags = classify_plant(p)
    for tag in tags:
        if tag in cat_to_id:
            plant_cat_relations.append(f"({plant_id}, {cat_to_id[tag]})")

lines.append("INSERT INTO `tanaman` (`id`, `nomor`, `nama`, `nama_latin`, `tanggal_tanam`, `bagian`, `manfaat_utama`, `cara_pengolahan`, `cara_menanam`) VALUES\n" + ",\n".join(plant_values) + ";\n")

lines.append("-- ========================================================")
lines.append("-- INSERT RELASI TANAMAN DAN KATEGORI (MANY-TO-MANY)")
lines.append("-- ========================================================")
lines.append("INSERT INTO `tanaman_kategori` (`tanaman_id`, `kategori_id`) VALUES\n" + ",\n".join(plant_cat_relations) + ";\n")

lines.append("-- ========================================================")
lines.append("-- 5. VIEW UNTUK MEMUDAHKAN QUERY (VIEW LENGKAP TANAMAN)")
lines.append("-- ========================================================")
lines.append("""CREATE OR REPLACE VIEW `v_tanaman_lengkap` AS
SELECT 
    t.`id`,
    t.`nomor`,
    t.`nama`,
    t.`nama_latin`,
    t.`tanggal_tanam`,
    DATE_FORMAT(t.`tanggal_tanam`, '%d %M %Y') AS `tanggal_tanam_formatted`,
    t.`bagian`,
    t.`manfaat_utama`,
    t.`cara_pengolahan`,
    t.`cara_menanam`,
    GROUP_CONCAT(k.`nama` ORDER BY k.`id` SEPARATOR ', ') AS `kategori_list`,
    GROUP_CONCAT(k.`color` ORDER BY k.`id` SEPARATOR ', ') AS `kategori_colors`,
    COUNT(k.`id`) AS `total_kategori`
FROM `tanaman` t
LEFT JOIN `tanaman_kategori` tk ON t.`id` = tk.`tanaman_id`
LEFT JOIN `kategori` k ON tk.`kategori_id` = k.`id`
GROUP BY t.`id`;
""")

lines.append("-- ========================================================")
lines.append("-- CONTOH QUERY QUERY PENGGUNAAN (SAMPLE QUERIES)")
lines.append("-- ========================================================")
lines.append("""
-- 1. Mengambil semua tanaman beserta kategori khasiatnya:
-- SELECT * FROM `v_tanaman_lengkap`;

-- 2. Menghitung jumlah tanaman per kategori:
-- SELECT k.`nama`, k.`color`, COUNT(tk.`tanaman_id`) AS `jumlah_tanaman`
-- FROM `kategori` k
-- LEFT JOIN `tanaman_kategori` tk ON k.`id` = tk.`kategori_id`
-- GROUP BY k.`id`
-- ORDER BY `jumlah_tanaman` DESC;

-- 3. Mencari tanaman untuk 'batuk' atau 'flu' berdasarkan kategori:
-- SELECT t.`nomor`, t.`nama`, t.`manfaat_utama`, k.`nama` AS `kategori`
-- FROM `tanaman` t
-- JOIN `tanaman_kategori` tk ON t.`id` = tk.`tanaman_id`
-- JOIN `kategori` k ON tk.`kategori_id` = k.`id`
-- WHERE k.`nama` = 'Pernapasan & Batuk';

-- 4. Pencarian teks lengkap (Fulltext Search):
-- SELECT `id`, `nomor`, `nama`, `nama_latin`, `manfaat_utama`
-- FROM `tanaman`
-- WHERE MATCH(`nama`, `nama_latin`, `bagian`, `manfaat_utama`) AGAINST('lambung maag' IN NATURAL LANGUAGE MODE);
""")

output_sql = "\n".join(lines)

with open("tanaman_herbal.sql", "w", encoding="utf-8") as f:
    f.write(output_sql)

print(f"Berhasil membuat tanaman_herbal.sql!")
print(f"Total tanaman: {len(tanaman_data)}")
print(f"Total relasi tanaman_kategori: {len(plant_cat_relations)}")
